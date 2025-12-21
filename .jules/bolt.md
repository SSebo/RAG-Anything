# Bolt's Journal

## 2024-05-22 - [Batch Processing Overhead]
**Learning:** `BatchParser` bypasses `ProcessorMixin` caching mechanisms. When processing documents in batch, checking if a file has already been processed or if its content is identical can save significant time.
**Action:** Ensure duplicate checks or content hashing happens before invoking expensive parsing logic, even in batch modes.
