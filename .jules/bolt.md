## 2024-05-22 - [Redundant File System Calls in Pipeline]
**Learning:** The document processing pipeline (`raganything/processor.py`) accessed file metadata multiple times (`stat()`) across different stages (validation, key generation, cache retrieval, storage). This accumulates latency in batch processing.
**Action:** When implementing or refactoring pipeline stages, fetch expensive metadata once at the entry point and pass it down as context/arguments to downstream functions.
