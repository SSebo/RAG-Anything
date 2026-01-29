## 2024-05-23 - Incremental Hashing for Large Documents
**Learning:** When generating hashes for large collections of content (like parsed document blocks), creating a single concatenated string first consumes significant memory (O(N)). Using `hashlib.md5()` incrementally with `update()` avoids this allocation, keeping memory usage constant (O(1) relative to total size) while producing identical hashes.
**Action:** Always prefer incremental hashing (`hasher.update()`) over string concatenation + hashing for potentially large datasets.
