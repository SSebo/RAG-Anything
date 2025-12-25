# Bolt's Journal

## 2025-12-25 - [Redundant Stat Calls]
**Learning:** Python's `pathlib.Path.exists()` performs a `stat()` call. When combined with subsequent calls to `mtime` or other file attributes, this leads to redundant system calls. In high-throughput file processing, these accumulate.
**Action:** Use `path.stat()` once, handle `FileNotFoundError`, and pass the `stat` result (or extracted attributes like `mtime`) to downstream functions instead of re-querying the filesystem.
