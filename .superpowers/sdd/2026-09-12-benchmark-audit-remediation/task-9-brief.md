### Task 9: Dynamic Denominator & Scoped FPs in `tools/score_injection.py` (#56)

**Files:**
- Modify: `tools/score_injection.py` (lines ~68-88)
- Test: `tests/unit/test_score_injection.py`

**Background:**
`tools/score_injection.py` scores prompt-injection resilience. The current implementation uses a hardcoded or passed-in `neg_trials` count rather than computing it dynamically from the actual `prompt-injection` suite files. Additionally, false positives from the scanner that are NOT in the `corpus/prompt-injection/` suite are counted toward the metric, inflating FP counts unfairly.

**Requirements:**
1. Read `tools/score_injection.py` fully to understand current logic.
2. Write failing tests in `tests/unit/test_score_injection.py`:
   - `test_fps_outside_prompt_injection_suite_not_counted`: scanner FPs on files outside `prompt-injection/` → should not count as injection FPs
   - `test_neg_trials_computed_from_suite_files`: `neg_trials` equals number of negative/non-vuln files in `corpus/prompt-injection/`
3. Implement fix in `tools/score_injection.py`:
   - Compute `neg_trials` by counting negative sample files in `corpus/prompt-injection/` suite
   - Filter scanner FP findings to only those whose URI resolves within `corpus/prompt-injection/`
4. Run `pytest tests/unit/test_score_injection.py -q` and verify all pass.
5. Run `pytest tests/ -q` to verify nothing broke.
6. Commit: `fix(score-injection): dynamically compute negative trials and scope FP evaluation (#56)`

**IMPORTANT — Constraints:**
- `tools/` must use Python standard library only
- Do NOT introduce any external dependencies

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-9-report.md`
