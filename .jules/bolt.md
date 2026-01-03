# Bolt's Journal

## 2024-05-22 - [Data Flow Optimization]
**Learning:** In `ProcessorMixin`, caching pre-calculated values (like `chunk_id` and formatted content) directly in the data list prevents redundant hashing and string formatting across sequential methods.
**Action:** Look for data structures passed through multiple processing steps and see if intermediate results can be attached to them instead of recomputed.

## 2024-05-22 - [File System Optimization]
**Learning:** `BatchParser` efficiency was improved by filtering files by extension *before* `is_file()` checks to reduce system calls.
**Action:** When scanning directories, apply cheap filters (string matching) before expensive ones (stat calls).

## 2024-05-22 - [File System Optimization]
**Learning:** `ProcessorMixin.parse_document` is faster using `try-except FileNotFoundError` around `stat()` than checking `exists()` first, avoiding double syscalls (TOCTOU).
**Action:** Use EAFP (Easier to Ask for Forgiveness than Permission) for file operations where the file is expected to exist.
