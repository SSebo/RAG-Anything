## 2024-05-22 - [Optimizing Hash Generation]
**Learning:** Large string concatenation before hashing is memory intensive. Streaming hashing prevents high memory usage.
**Action:** Replace `"\n".join(content_hash_data)` followed by `compute_mdhash_id` with streaming updates to `hashlib.md5` object in `_generate_content_based_doc_id`.
