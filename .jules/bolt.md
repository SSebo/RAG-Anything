## 2024-05-23 - Path.stat caching
**Learning:** `pathlib.Path` objects do not cache `stat()` results. In high-frequency loops or recursive calls (like checking cache validity), repeated `stat()` calls can become a bottleneck.
**Action:** Lift `stat()` calls to the highest possible level in the call stack and pass the result (e.g., `mtime`) down to helper functions.
