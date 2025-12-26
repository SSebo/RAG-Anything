# Bolt's Journal

## 2025-12-26 - Python File System Calls
**Learning:** `Path.exists()` internally calls `stat()`. Checking `exists()` and then accessing `st_mtime` results in two system calls.
**Action:** Use `try: stat() except FileNotFoundError` to replace `exists()` + `stat()` patterns when you need file metadata anyway. This reduces system calls by 50% for existing files.
