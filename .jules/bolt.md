## 2024-05-23 - [Optimizing Hash Generation]
**Learning:** Large string concatenation (using `join`) for hashing entire documents creates massive temporary strings, leading to memory pressure. Incremental hashing with `hashlib.md5().update()` is far more memory efficient and about 70% faster for large lists.
**Action:** When generating IDs from large collections of data, always favor incremental hashing over creating a single large string representation.
