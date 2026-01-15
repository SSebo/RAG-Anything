## 2024-05-23 - [Optimizing stat calls in file processing]
**Learning:** Python's `pathlib.Path.exists()` calls `stat()` internally. In a file processing pipeline, checking existence and then getting modification time results in redundant system calls.
**Action:** Use `path.stat()` once in a try-except block to handle existence checks and retrieve metadata simultaneously, then pass the `mtime` to downstream functions.
