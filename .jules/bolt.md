## 2024-05-23 - Pathlib Performance Trap
**Learning:** `Path.is_file()` triggers a system call (stat), which is expensive when scanning large directory trees. `Path.suffix` is a cheap string operation.
**Action:** Always filter by cheap string attributes (like `suffix` or `name`) BEFORE calling `is_file()` or `exists()` in loops. In `raganything`, this reduced scan time by >60x for directories with many unsupported files.
