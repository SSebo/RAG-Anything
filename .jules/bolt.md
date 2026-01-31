## 2024-05-23 - Incremental Hashing for Large Documents
**Learning:** `_generate_content_based_doc_id` was constructing a massive string via `"\n".join()` just to compute an MD5 hash. For large documents (100k blocks), this took ~1s. Incremental hashing reduced this to ~0.26s and eliminated the memory spike.
**Action:** Always prefer `hashlib.md5().update()` inside loops over `"".join()` when computing hashes of large collections.
