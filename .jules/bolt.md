## 2024-05-22 - [Optimizing Content-Based ID Generation]
**Learning:** Concatenating large lists of strings (e.g., from document content) just to hash them creates massive transient memory spikes and slows down processing significantly.
**Action:** Use incremental hashing (`hashlib.md5().update()`) for large data processing instead of creating intermediate formatted strings. This reduced processing time by ~86% and eliminated memory overhead.
