## 2024-05-23 - [Filesystem Stat Overhead]
**Learning:** Checking `path.is_file()` or `path.stat()` involves a system call that can be expensive when repeated thousands of times.
**Action:** When filtering files, check in-memory attributes (like `path.suffix`) before making system calls. When multiple methods need file metadata (like mtime), fetch it once and pass it around.