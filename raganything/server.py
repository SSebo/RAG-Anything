
import os
import asyncio
import logging
from typing import Dict, Optional, List, Any
from fastapi import FastAPI, UploadFile, File, HTTPException, Depends, BackgroundTasks
from fastapi.concurrency import run_in_threadpool
from pydantic import BaseModel
from contextlib import asynccontextmanager

from lightrag.llm.openai import openai_complete_if_cache, openai_embed
from lightrag.utils import EmbeddingFunc
from raganything import RAGAnything, RAGAnythingConfig
from raganything.parser import MineruParser, DoclingParser

# Import storage implementations from LightRAG
from lightrag.kg.redis_impl import RedisKVStorage, RedisDocStatusStorage
from lightrag.kg.postgres_impl import PGVectorStorage
from lightrag.kg.memgraph_impl import MemgraphStorage

# Initialize logger
logger = logging.getLogger("raganything_server")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

# Configuration from Environment Variables
REDIS_URI = os.getenv("REDIS_URI", "redis://localhost:6379")
POSTGRES_URI = os.getenv("POSTGRES_URI", "postgresql://postgres:password@localhost:5432/lightrag")
MEMGRAPH_URI = os.getenv("MEMGRAPH_URI", "bolt://localhost:7687")
MEMGRAPH_USER = os.getenv("MEMGRAPH_USER", "")
MEMGRAPH_PASSWORD = os.getenv("MEMGRAPH_PASSWORD", "")
WORKING_DIR_BASE = os.getenv("WORKING_DIR_BASE", "/tmp/raganything_workspaces")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
EMBEDDING_DIM = int(os.getenv("EMBEDDING_DIM", "3072"))
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

# --- Models ---

class QueryRequest(BaseModel):
    query: str
    mode: str = "hybrid"
    multimodal_content: Optional[List[Dict[str, Any]]] = None

class QueryResponse(BaseModel):
    answer: str

class UploadResponse(BaseModel):
    filename: str
    status: str
    message: str

# --- Manager ---

class WorkspaceManager:
    def __init__(self):
        self._instances: Dict[str, RAGAnything] = {}
        self._lock = asyncio.Lock()

    async def get_instance(self, workspace: str) -> RAGAnything:
        async with self._lock:
            if workspace not in self._instances:
                logger.info(f"Initializing RAGAnything for workspace: {workspace}")
                self._instances[workspace] = await self._create_instance(workspace)
            return self._instances[workspace]

    async def _create_instance(self, workspace: str) -> RAGAnything:
        # Define LLM and Embedding functions
        def llm_model_func(prompt, system_prompt=None, history_messages=[], **kwargs):
            return openai_complete_if_cache(
                LLM_MODEL,
                prompt,
                system_prompt=system_prompt,
                history_messages=history_messages,
                api_key=OPENAI_API_KEY,
                base_url=OPENAI_BASE_URL,
                **kwargs,
            )

        embedding_func = EmbeddingFunc(
            embedding_dim=EMBEDDING_DIM,
            max_token_size=8192,
            func=lambda texts: openai_embed(
                texts,
                model=EMBEDDING_MODEL,
                api_key=OPENAI_API_KEY,
                base_url=OPENAI_BASE_URL,
            ),
        )

        def vision_model_func(prompt, system_prompt=None, history_messages=[], image_data=None, messages=None, **kwargs):
             if messages:
                return openai_complete_if_cache(
                    "gpt-4o",
                    "",
                    system_prompt=None,
                    history_messages=[],
                    messages=messages,
                    api_key=OPENAI_API_KEY,
                    base_url=OPENAI_BASE_URL,
                    **kwargs,
                )
             elif image_data:
                 return openai_complete_if_cache(
                    "gpt-4o",
                    "",
                    system_prompt=None,
                    history_messages=[],
                    messages=[
                        {"role": "system", "content": system_prompt} if system_prompt else None,
                        {"role": "user", "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}
                        ]} if image_data else {"role": "user", "content": prompt}
                    ],
                    api_key=OPENAI_API_KEY,
                    base_url=OPENAI_BASE_URL,
                    **kwargs,
                )
             else:
                 return llm_model_func(prompt, system_prompt, history_messages, **kwargs)

        # We pass workspace via addon_params, which LightRAG's storage implementations check.
        # Verified:
        # - RedisKVStorage, RedisDocStatusStorage: Use self.workspace or addon_params['workspace'] to suffix namespace.
        # - PGVectorStorage: Uses workspace column in tables.
        # - MemgraphStorage: Uses workspace label (e.g. :workspace_name) on nodes.

        # We set working_dir to /tmp or something that monitor watches, but we expect *no* persistence files there.
        # The monitor will alert if any files appear there, which would indicate leakage.
        workspace_dir = os.path.join(WORKING_DIR_BASE, workspace)
        # Ensure it exists (LightRAG might check for it) but it should stay empty
        os.makedirs(workspace_dir, exist_ok=True)

        config = RAGAnythingConfig(
            working_dir=workspace_dir,
            enable_image_processing=True,
            enable_table_processing=True,
            enable_equation_processing=True,
        )

        lightrag_kwargs = {
            "kv_storage": RedisKVStorage,
            "doc_status_storage": RedisDocStatusStorage,
            "vector_storage": PGVectorStorage,
            "graph_storage": MemgraphStorage,
            "kv_storage_cls_kwargs": {
                "redis_url": REDIS_URI,
            },
            "doc_status_storage_cls_kwargs": {
                 "redis_url": REDIS_URI,
            },
            "vector_db_storage_cls_kwargs": {
                 "dsn": POSTGRES_URI,
            },
            "graph_storage_cls_kwargs": {
                "uri": MEMGRAPH_URI,
                "username": MEMGRAPH_USER,
                "password": MEMGRAPH_PASSWORD,
            },
            # Explicitly pass workspace. LightRAG storage classes prioritize this or self.workspace.
            # Passing it in addon_params is the standard way to inject context into storage __init__ or methods.
            "addon_params": {
                "workspace": workspace
            }
        }

        rag = RAGAnything(
            config=config,
            llm_model_func=llm_model_func,
            vision_model_func=vision_model_func,
            embedding_func=embedding_func,
            lightrag_kwargs=lightrag_kwargs
        )

        # Ensure LightRAG is initialized and parse_cache uses Redis (inherited from kv_storage in LightRAG 1.0+)
        await rag._ensure_lightrag_initialized()

        return rag

manager = WorkspaceManager()

# --- Background Monitoring ---

async def monitor_working_dir():
    """Monitors the working directory base for any file creation and logs errors."""
    while True:
        try:
            if os.path.exists(WORKING_DIR_BASE):
                for root, dirs, files in os.walk(WORKING_DIR_BASE):
                    # Filter out temporary upload processing directories if we can distinguish them.
                    # Or better: The upload handler should use a completely different /tmp path
                    # that is NOT inside WORKING_DIR_BASE.
                    # Current implementation: Upload uses python's tempfile (usually /tmp),
                    # but RAGAnything might generate output in `output_dir`.

                    if files:
                        for file in files:
                            # Alert if specific LightRAG storage files appear, or any file that isn't ephemeral
                            # LightRAG default storage files: kv_store.json, graph_data.json, etc.
                            if file.endswith(".json") or file.endswith(".bin"):
                                logger.error(f"SECURITY ALERT: Persistence file created in working directory (should be external only): {os.path.join(root, file)}")
                            else:
                                logger.warning(f"File detected in working dir: {os.path.join(root, file)}")
            else:
                 os.makedirs(WORKING_DIR_BASE, exist_ok=True)
        except Exception as e:
            logger.error(f"Error in monitor_working_dir: {e}")

        await asyncio.sleep(60)

# --- FastAPI App ---

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting RAGAnything Server...")
    monitor_task = asyncio.create_task(monitor_working_dir())
    yield
    logger.info("Shutting down RAGAnything Server...")
    monitor_task.cancel()
    for workspace, rag in manager._instances.items():
        await rag.finalize_storages()

app = FastAPI(title="RAGAnything Enterprise API", lifespan=lifespan)

@app.post("/api/v1/{workspace}/upload", response_model=UploadResponse)
async def upload_document(
    workspace: str,
    file: UploadFile = File(...),
):
    try:
        rag = await manager.get_instance(workspace)

        import tempfile
        import shutil

        # Save upload to system temp dir (not monitored WORKING_DIR_BASE)
        suffix = os.path.splitext(file.filename)[1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = tmp.name

        # Output to another system temp dir
        temp_output_dir = tempfile.mkdtemp()

        try:
            # Process the document
            # Note: process_document_complete is async, but might contain blocking CPU operations (parsing).
            # ideally we should offload CPU heavy tasks to a separate process or thread,
            # but since process_document_complete is async, we await it directly here.
            await rag.process_document_complete(
                file_path=tmp_path,
                output_dir=temp_output_dir,
                parse_method="auto"
            )

        finally:
             if os.path.exists(tmp_path):
                os.remove(tmp_path)
             if os.path.exists(temp_output_dir):
                shutil.rmtree(temp_output_dir, ignore_errors=True)

        return UploadResponse(filename=file.filename, status="success", message="Document processed successfully")

    except Exception as e:
        logger.error(f"Error uploading file for workspace {workspace}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/{workspace}/query", response_model=QueryResponse)
async def query_document(
    workspace: str,
    request: QueryRequest
):
    try:
        rag = await manager.get_instance(workspace)

        if request.multimodal_content:
            answer = await rag.aquery_with_multimodal(
                request.query,
                multimodal_content=request.multimodal_content,
                mode=request.mode
            )
        else:
            answer = await rag.aquery(request.query, mode=request.mode)

        return QueryResponse(answer=str(answer))

    except Exception as e:
        logger.error(f"Error querying workspace {workspace}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
