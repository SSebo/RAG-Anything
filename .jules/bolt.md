
## 2024-05-22 - Memory Optimization in Document ID Generation
**Learning:** Generating document IDs by joining all content strings into a single large string causes significant memory spikes for large documents (e.g., 39MB for 100k items).
**Action:** Use incremental hashing (`hashlib.md5().update()`) instead of string concatenation. This reduces memory usage to near zero for the hashing process while maintaining the same hash output. Always ensure `hashlib` is imported when replacing external hashing utilities.
