## 2026-01-19 - Redundant filesystem stat calls in ProcessorMixin
**Learning:** `ProcessorMixin.parse_document` and its helper methods (`_generate_cache_key`, `_get_cached_result`, `_store_cached_result`) each independently called `file_path.stat()`, resulting in 3-4 filesystem operations per file.
**Action:** When designing or refactoring processing pipelines involving file metadata, fetch the metadata (like mtime) once at the entry point and pass it down to helper methods.
