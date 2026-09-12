# Task 3 Report: Sanitizer Prefix Matching Asymmetry (#54)

## Status
DONE

## Commit
`73a3aa1a7d5bc9a2be9d1301ca3394638df87945`

## Changes
- **`tools/evaluate_sanitizers.py`**:
  - Added `normalize_candidate_path` to sanitize URIs across platform separators, `file://` schemes, and relative prefixes.
  - Added `matches_sanitizer_path` supporting repo-relative, corpus-relative, suite-relative, filename-only, and absolute paths with case-insensitivity.
  - Replaced asymmetric finding matching loop in `evaluate_sanitizers` with `matches_sanitizer_path`.
- **`tests/contract/test_sanitizer_matrix.py`**:
  - Added `test_relative_scanner_uris_penalized` verifying suite-relative (`python/allowlist_lookup.py`) and corpus-relative (`sanitizers/go/allowlist_lookup.go`) findings trigger false-positive penalties.
- **`tests/unit/test_evaluate_sanitizers.py`**:
  - Added unit test suite covering positive prefix variations (repo-relative, corpus-relative, suite-relative, filename-only, absolute, file://, Windows backslashes).
  - Added negative path matching tests ensuring unrelated folders and file variants do not match.
  - Added case insensitivity tests for Java samples.
  - Added end-to-end `evaluate_sanitizers` tests across all prefix variations.

## Test Results
```
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 27 items

tests/contract/test_sanitizer_matrix.py ......                           [ 22%]
tests/unit/test_evaluate_sanitizers.py .....................             [100%]

============================== 27 passed in 0.04s ===============================
```
Full suite: 492 passed in 4.86s.
