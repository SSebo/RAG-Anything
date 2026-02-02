## 2025-02-20 - Incremental Hashing for Large Content
**Learning:** Large string concatenation (e.g., `"\n".join(large_list)`) creates massive memory pressure when processing large documents. Using incremental hashing (`hashlib.md5().update()`) avoids this completely.
**Action:** When generating hashes from lists of data, always use incremental updating instead of creating intermediate strings.
