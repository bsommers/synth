# Task 7 Report: Greedy Alias Priority Inversion in `tools/evaluate_scanner.py` (#58)

- **Status**: DONE
- **Commit SHA**: `edc1aa88885f706748723b7d5b85aa49aabefbfd`
- **Branch**: `audit-remediation`

## Summary of Changes
1. **Candidate Sorting Priority (#58)**:
   - In `tools/evaluate_scanner.py`, candidate tuple expanded to include `not is_exact` as the primary sort dimension: `(not is_exact, dist, g.start_line, s.start_line, s_idx, g_idx)`.
   - Candidates sorted by `key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5])`.
   - Ensures exact `ruleId` matches (`is_exact=True` -> `0`) are sorted ahead of alias matches (`is_exact=False` -> `1`), preventing greedy alias stealing when competing for gold finding slots.
2. **Unit Tests**:
   - Added `test_exact_match_wins_over_alias_match` in `tests/unit/test_evaluate_scanner.py` covering:
     - Exact match at distance 1 vs alias match at distance 0 competing for same gold finding.
     - Two gold findings where alias priority inversion would starve an exact match, causing false negatives and false positives.
     - Exact match and alias match at identical location competing for one gold finding.
   - Followed TDD: test failed prior to fix with `AssertionError: assert 1 == 0` (alias match stealing at distance 0), passed after fix.

## Test Results
- `pytest tests/unit/test_evaluate_scanner.py -q`: 25 passed in 0.07s
