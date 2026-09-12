### Task 7: Greedy Alias Priority Inversion in `tools/evaluate_scanner.py` (#58)

**Files:**
- Modify: `tools/evaluate_scanner.py` (lines ~103-115 — candidate sorting)
- Test: `tests/unit/test_evaluate_scanner.py`

**Background:**
The current candidate sort order is `(dist, g_line, s_line, s_idx, g_idx)`. When `allow_aliases=True`, an alias-matched finding at distance 0 can steal a gold slot from an exact-matched finding at the same distance, because alias matches are not distinguished from exact matches during sort. This means the exact ruleId match may be left unmatched while the alias match wins, producing a false FP.

**Current code (tools/evaluate_scanner.py ~line 112):**
```python
candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4]))
```
And tuples are: `(dist, g_line, s_line, s_idx, g_idx)`

**Requirements:**
1. Write a failing test in `tests/unit/test_evaluate_scanner.py` (or add to existing) named `test_exact_match_wins_over_alias_match`:
   - Gold: one finding `CWE-078` at `app.py:10`
   - Scanner: two findings — `CWE-078` (exact) at `app.py:10`, and `CWE-077` (alias of 078) at `app.py:10`
   - With `allow_aliases=True, tolerance=3`: expect 2 TPs (both matched), exact match paired to gold, alias gets no additional gold to consume → 1 TP + 1 FP
   - The key invariant: exact `ruleId` match should be preferred over alias match when competing for the same gold slot.
2. Fix in `tools/evaluate_scanner.py`: prepend a boolean `not is_exact` to the sort key:
   ```python
   is_exact = (g.rule_id == s.rule_id)
   candidates.append((not is_exact, dist, g.start_line, s.start_line, s_idx, g_idx))
   candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5]))
   ```
   This ensures exact matches sort before alias matches at same distance.
3. Run `pytest tests/unit/test_evaluate_scanner.py -q` and verify all pass.
4. Commit: `fix(evaluate-scanner): prioritize exact ruleId match over alias match in candidate sorting (#58)`

**IMPORTANT — Git State:** HEAD is at branch `audit-remediation`. The current latest commit is:
`28c0a81 fix(comparator): support SARIF uriBaseId resolution, rfind corpus anchoring, and boundary URI matching (#59, #60, #61)`
Do `git pull` or `git status` first to confirm clean state before editing.

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-7-report.md`
