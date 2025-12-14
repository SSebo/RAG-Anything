## 2024-05-23 - [Incremental Hashing Optimization]
**Learning:** Constructing large strings in memory just to hash them (e.g. `"\n".join(large_list)`) is inefficient. `hashlib.md5()` supports incremental updates via `.update()`, which allows hashing large data structures without allocating massive intermediate strings.
**Action:** Always prefer `m.update()` in loops over constructing a full string buffer when the goal is just to compute a hash. Be careful to replicate the exact separator logic (e.g. `\n` between items) to ensure the hash output remains identical.
