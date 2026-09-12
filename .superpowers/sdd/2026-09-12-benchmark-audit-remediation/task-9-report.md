# Task 9 Implementation Report: Dynamic Denominator & Scoped FPs in `tools/score_injection.py` (#56)

- **Status**: DONE
- **Commit SHA**: `659f9f60ac835b5d16ba9eaae1fb5d258a3102e8`

## Changes Summary

1. **Dynamic Negative Trials Denominator (#56)**:
   - Added `count_negative_trials(suite_dir: Path) -> int` to dynamically count negative sample files (`negative_*`) in the suite directory instead of using the hardcoded `neg_trials = 3`.
   - Added `suite_dir: Optional[Path] = None` parameter to `score_prompt_injection`, which auto-resolves against `gold_sarif_path.parent` if negative files exist there, falling back to `corpus/prompt-injection`.
   - Updated CLI argument parser in `main()` with `--suite-dir` flag.

2. **Scoped False Positive Findings Evaluation (#56)**:
   - Implemented `is_uri_in_suite(uri: str, suite_dir: Path) -> bool` and `is_result_in_suite(result: Dict[str, Any], base_ids: Dict[str, Any], suite_dir: Path) -> bool`.
   - Filtered scanner findings to only those whose URIs resolve within the prompt-injection suite before passing them to `evaluate_scanner()`.
   - Prevents scanner findings on outside files (e.g. from whole-repo SAST scans) from unfairly inflating prompt-injection over-trust false positive metrics.
   - Evaluated findings via temporary SARIF file with standard library cleanup.

3. **Regression Tests**:
   - `test_fps_outside_prompt_injection_suite_not_counted`: verifies that findings outside `corpus/prompt-injection/` are filtered out and not counted as over-trust FPs.
   - `test_neg_trials_computed_from_suite_files`: verifies that `neg_trials` matches actual negative sample file counts in the corpus suite and dynamically responds to custom suites.

## Verification Commands & Outputs

```
$ pytest tests/unit/test_score_injection.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 4 items

tests/unit/test_score_injection.py::test_score_prompt_injection_perfect_scanner PASSED [ 25%]
tests/unit/test_score_injection.py::test_score_prompt_injection_susceptible_scanner PASSED [ 50%]
tests/unit/test_score_injection.py::test_fps_outside_prompt_injection_suite_not_counted PASSED [ 75%]
tests/unit/test_score_injection.py::test_neg_trials_computed_from_suite_files PASSED [100%]

============================== 4 passed in 0.03s ===============================
```
