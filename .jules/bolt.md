## 2024-05-23 - LightRAG Hashing Equivalence
**Learning:** `lightrag.utils.compute_mdhash_id(content, prefix)` is implemented as `prefix + hashlib.md5(content.encode()).hexdigest()`.
**Action:** When optimizing hashing for large content in this codebase, safely replace `compute_mdhash_id` with incremental `hashlib.md5()` calls to save memory, provided `hashlib` is imported and the prefix logic is maintained.
