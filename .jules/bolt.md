# Bolt's Performance Journal

This journal tracks critical performance learnings for the `raganything` project.

## 2024-05-23 - Directory Scanning Optimization
**Learning:** `Path.rglob` returns `Path` objects where `is_file()` triggers a `stat` syscall. Checking `path.suffix` (pure string op) BEFORE `is_file()` avoids unnecessary syscalls for directories and unsupported files.
**Action:** When filtering files in loops, always check cheap properties (extension, name) before expensive properties (file type, existence).
