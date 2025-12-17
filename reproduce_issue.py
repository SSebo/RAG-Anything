
import asyncio
import hashlib
from typing import Dict, Any, List

# Simulation of lightrag.utils.compute_mdhash_id
def compute_mdhash_id(content: str, prefix: str = "") -> str:
    # Simulate work
    hash_object = hashlib.md5(content.encode())
    return prefix + hash_object.hexdigest()

# Simulate the class and method flow
class MockProcessor:
    def __init__(self):
        self.lightrag = MockLightRAG()
        pass

    async def _process_multimodal_content_batch_type_aware(
        self, multimodal_items: List[Dict[str, Any]], file_path: str, doc_id: str
    ):
        # ... logic ...
        # Assume stage 1 is done and we have multimodal_data_list
        multimodal_data_list = []
        for i, item in enumerate(multimodal_items):
             multimodal_data_list.append({
                 "index": i,
                 "content_type": item["type"],
                 "description": f"desc {i}",
                 "entity_info": {"entity_name": f"entity {i}"},
                 "original_item": item,
                 "chunk_order_index": i,
                 "item_info": {}
             })

        # Stage 2: Convert to LightRAG chunks format
        lightrag_chunks = self._convert_to_lightrag_chunks_type_aware(
            multimodal_data_list, file_path, doc_id
        )

        # Stage 3
        await self._store_multimodal_main_entities(
            multimodal_data_list, lightrag_chunks, file_path, doc_id
        )

        # Stage 5
        # Simulate chunk_results which usually comes from Stage 4
        chunk_results = [({}, {}) for _ in range(len(lightrag_chunks))]

        await self._batch_add_belongs_to_relations_type_aware(
            chunk_results, multimodal_data_list
        )

    def _convert_to_lightrag_chunks_type_aware(
        self, multimodal_data_list: List[Dict[str, Any]], file_path: str, doc_id: str
    ) -> Dict[str, Any]:
        chunks = {}
        for data in multimodal_data_list:
            formatted_chunk_content = self._apply_chunk_template(
                data["content_type"], data["original_item"], data["description"]
            )
            chunk_id = compute_mdhash_id(formatted_chunk_content, prefix="chunk-")

            # BEFORE OPTIMIZATION: data is not updated
            # AFTER OPTIMIZATION: data IS updated
            data["formatted_content"] = formatted_chunk_content
            data["chunk_id"] = chunk_id

            chunks[chunk_id] = {"content": formatted_chunk_content}
        return chunks

    async def _store_multimodal_main_entities(
        self,
        multimodal_data_list: List[Dict[str, Any]],
        lightrag_chunks: Dict[str, Any],
        file_path: str,
        doc_id: str = None,
    ):
        for data in multimodal_data_list:
             # BEFORE: recalculate
             # formatted_chunk_content = self._apply_chunk_template(...)
             # chunk_id = compute_mdhash_id(...)

             # AFTER: use cached
             formatted_chunk_content = data.get("formatted_content")
             chunk_id = data.get("chunk_id")

             if formatted_chunk_content is None:
                 print("Missed cache in _store_multimodal_main_entities")
                 formatted_chunk_content = self._apply_chunk_template(
                    data["content_type"], data["original_item"], data["description"]
                 )
                 chunk_id = compute_mdhash_id(formatted_chunk_content, prefix="chunk-")
             else:
                 print("Hit cache in _store_multimodal_main_entities")

    async def _batch_add_belongs_to_relations_type_aware(
        self, chunk_results: List[tuple], multimodal_data_list: List[Dict[str, Any]]
    ) -> List[tuple]:
        for data in multimodal_data_list:
             # BEFORE: recalculate
             # ...

             # AFTER: use cached
             formatted_chunk_content = data.get("formatted_content")
             chunk_id = data.get("chunk_id")

             if formatted_chunk_content is None:
                 print("Missed cache in _batch_add_belongs_to_relations_type_aware")
             else:
                 print("Hit cache in _batch_add_belongs_to_relations_type_aware")
        return []

    def _apply_chunk_template(self, content_type, original_item, description):
        # Simulate formatting
        return f"{content_type}:{description}"

class MockLightRAG:
    class MockTokenizer:
        def encode(self, s):
            return [1] * len(s)
    def __init__(self):
        self.tokenizer = self.MockTokenizer()

async def main():
    processor = MockProcessor()
    items = [{"type": "image"}, {"type": "table"}]
    await processor._process_multimodal_content_batch_type_aware(items, "file.pdf", "doc-1")

if __name__ == "__main__":
    asyncio.run(main())
