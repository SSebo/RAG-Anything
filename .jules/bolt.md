## 2024-05-23 - Streaming Hash for Large Documents
**Learning:** In RAG systems, creating a "signature" string for a large document by joining all content parts (e.g., `"\n".join(content_list)`) creates a massive temporary string in memory. This can be a bottleneck and cause memory pressure.
**Action:** Use `hashlib`'s streaming `.update()` method to compute the hash incrementally without allocating the full string. This is safer for memory and faster for very large documents.
