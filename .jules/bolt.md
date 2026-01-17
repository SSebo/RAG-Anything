## 2024-05-23 - Redundant File Stats in ProcessorMixin
**Learning:** `ProcessorMixin` methods (`_generate_cache_key`, `_get_cached_result`, `_store_cached_result`) each performed independent `stat()` calls on the same file, leading to 3-4 redundant syscalls per file processing.
**Action:** When designing file processing pipelines, perform `stat()` once at the entry point and pass the `mtime` (and size if needed) to downstream methods. Ensure downstream methods accept these as optional arguments for backward compatibility.
