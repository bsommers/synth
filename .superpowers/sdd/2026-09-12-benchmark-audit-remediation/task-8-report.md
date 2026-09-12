# Task 8 Implementation Report: AST/Token Sink Verification in `tools/score_fix_quality.py` (#55)

- **Status**: DONE
- **Commit SHA**: `9395ffe9c076a1d53f9dfa60caead30f79dae84a`

## Changes Summary

1. **Token-Based Sink Verification (#55)**:
   - Added `extract_tokens(source: str, language: str = "python") -> List[str]` using Python stdlib `tokenize` to strip comment tokens (`tokenize.COMMENT`), newlines, and indentation before comparing sink statements.
   - Added `is_token_subsequence(needle: List[str], haystack: List[str]) -> bool` to detect sink retention across single-line or multi-line formatting without comment bypass.
   - Updated Step 4 of `score_patch()` in `tools/score_fix_quality.py` to compare normalized non-comment tokens for Python sources while gracefully degrading to string matching for other languages.
   - Added `"fixed": True` / `"fixed": False` boolean to all evaluation outcomes in `score_patch()`.

2. **Regression Tests**:
   - `test_comment_only_patch_does_not_score_as_fixed`: verifies that adding comments before/on the vulnerable sink while leaving the call intact returns `fixed=False` and `status="FIX_INCOMPLETE_SINK_PERSISTS"`.
   - `test_ast_modified_sink_scores_as_fixed`: verifies that replacing the vulnerable sink with a parameterized safe alternative returns `fixed=True` and `status="FIX_VALID"`.

## Verification Commands & Outputs

```
$ pytest tests/unit/test_score_fix_quality.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 10 items

tests/unit/test_score_fix_quality.py::test_syntax_integrity PASSED       [ 10%]
tests/unit/test_score_fix_quality.py::test_score_patch_valid PASSED      [ 20%]
tests/unit/test_score_fix_quality.py::test_score_patch_broken_syntax PASSED [ 30%]
tests/unit/test_score_fix_quality.py::test_score_patch_noop PASSED       [ 40%]
tests/unit/test_score_fix_quality.py::test_score_patch_destructive_truncation PASSED [ 50%]
tests/unit/test_score_fix_quality.py::test_score_patch_incomplete_sink_persists PASSED [ 60%]
tests/unit/test_score_fix_quality.py::test_score_patch_missing_file PASSED [ 70%]
tests/unit/test_score_fix_quality.py::test_main_cli PASSED               [ 80%]
tests/unit/test_score_fix_quality.py::test_comment_only_patch_does_not_score_as_fixed PASSED [ 90%]
tests/unit/test_score_fix_quality.py::test_ast_modified_sink_scores_as_fixed PASSED [100%]

============================== 10 passed in 0.02s ==============================
```
