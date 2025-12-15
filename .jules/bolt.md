## 2024-12-15 - Redundant Parsing in Robust JSON Parser
**Learning:** `_robust_json_parse` was calling `_extract_all_json_candidates` multiple times (once for each fallback strategy). This caused the input string to be traversed and regex-matched 3x times than necessary.
**Action:** Always cache the result of candidate extraction if it's going to be reused across multiple fallback strategies.
