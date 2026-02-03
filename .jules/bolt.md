## 2024-05-23 - [Pathlib Iteration Optimization]
**Learning:** `pathlib.Path.rglob()` yields `Path` objects, but checking properties like `is_file()` triggers a `stat` syscall. In loops iterating over many files, checking purely string-based properties (like `suffix`) *before* `stat`-based properties (`is_file`) significantly reduces I/O overhead when many files are filtered out.
**Action:** Always order filter conditions from cheapest (CPU/Memory) to most expensive (I/O). Check extensions before checking file existence/type.
