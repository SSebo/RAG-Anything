## 2024-05-23 - [Optimize File Filtering Order]
**Learning:** In `pathlib` based directory traversals (`rglob`/`glob`), checking string properties (like `.suffix`) BEFORE system calls (`.is_file()`) significantly reduces overhead when filtering large directories with many irrelevant files.
**Action:** Always order lightweight checks (string matching) before heavyweight checks (IO/syscalls) in loop conditions.
