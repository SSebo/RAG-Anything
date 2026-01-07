## 2024-05-23 - [Redundant Stat Calls in Processor]
**Learning:** File processing pipelines often redundantly check file status (exists, mtime) across multiple methods (validation, cache key generation, cache checking, storage). Passing the `stat` result or `mtime` through the pipeline significantly reduces I/O syscalls.
**Action:** When designing or optimizing file processing flows, perform `stat()` once at the entry point and pass the result (or specific attributes like `mtime`) to downstream methods.
