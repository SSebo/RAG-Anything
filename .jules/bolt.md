## 2024-10-24 - Incremental Hashing for Large Documents
**Learning:** `raganything` processes documents by creating a single large string signature for ID generation. This causes memory spikes scaling with document size (approx 3x content size).
**Action:** Use incremental hashing (`hashlib.md5().update()`) instead of concatenation (`"".join()`) for ID generation in `ProcessorMixin`. This avoids materializing the full signature string.
