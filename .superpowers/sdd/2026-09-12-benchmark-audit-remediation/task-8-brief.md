### Task 8: AST/Token Sink Verification in `tools/score_fix_quality.py` (#55)

**Files:**
- Modify: `tools/score_fix_quality.py` (lines ~86-105)
- Test: `tests/unit/test_score_fix_quality.py`

**Background:**
`tools/score_fix_quality.py` checks whether a scanner-proposed fix actually modifies the vulnerable sink. The current implementation does a naive string comparison. This allows comment-only patches (e.g., adding `# fixed` before the vulnerable call) to pass the check without any semantic change to the code. Scanners can game the metric by commenting near the sink without removing the vulnerability.

**Requirements:**
1. Read current `tools/score_fix_quality.py` to understand the sink modification check (lines 86-105). Note any imports used.
2. Write failing tests in `tests/unit/test_score_fix_quality.py`:
   - `test_comment_only_patch_does_not_score_as_fixed`: patch that adds a comment before the sink but leaves the sink call unchanged → expect `fixed=False`
   - `test_ast_modified_sink_scores_as_fixed`: patch that removes the sink call and replaces with safe alternative → expect `fixed=True`
3. Implement fix in `tools/score_fix_quality.py`:
   - Use Python's `tokenize` module (stdlib) to strip comment tokens before comparing sink lines
   - OR use `ast.parse` + `ast.unparse` (Python 3.9+) to normalize before comparison
   - Only stdlib — no external AST libraries
4. Run `pytest tests/unit/test_score_fix_quality.py -q` and verify all pass.
5. Run `pytest tests/ -q` to verify nothing else broke.
6. Commit: `fix(score-fix): tokenize sink comparison to prevent comment bypass (#55)`

**IMPORTANT — Constraints:**
- `tools/` must use Python standard library only
- Do NOT introduce any external dependencies
- The fix must handle at minimum Python source files; other languages gracefully degrade to string comparison

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-8-report.md`
