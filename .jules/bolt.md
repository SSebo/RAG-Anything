## 2024-05-23 - [Python Path.stat() Optimization]
**Learning:** `pathlib.Path.stat()` can be a hidden performance bottleneck when called repeatedly on the same file path in a sequence of operations (e.g., check existence, generate cache key, check cache). In `ProcessorMixin`, refactoring to call `stat()` once and pass `mtime` around reduced system calls from 3+ to 1 per file.
**Action:** When designing file processing pipelines, retrieve file metadata (like `mtime`) once at the entry point and pass it to downstream methods instead of re-fetching it.
