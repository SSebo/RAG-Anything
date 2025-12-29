# Bolt's Journal

## 2025-12-29 - Optimization: Incremental Hashing for Document IDs
**Learning:** Replaced large string concatenation with incremental MD5 hashing in `_generate_content_based_doc_id`.
**Action:** When handling large lists of strings for hashing, always prefer incremental hashing to avoid massive memory allocation for the joined string. Note the coupling with external library hashing strategies.
