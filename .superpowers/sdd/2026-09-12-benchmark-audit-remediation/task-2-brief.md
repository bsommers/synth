### Task 2: Fix Relative URI Shape Misattribution and Alias Matching in `tools/recall_by_shape.py` (#53, #62)

**Files:**
- Modify: `tools/recall_by_shape.py:32-41,75-130`
- Test: `tests/unit/test_recall_by_shape.py`

**Interfaces:**
- Consumes: `rules_match` from `tools.technique_mapping`.
- Produces: Correct non-negative FP counts and alias support in shape breakdowns.

**Requirements:**
1. In `tools/recall_by_shape.py`:
   - Import `rules_match` from `tools.technique_mapping`.
   - Update `recall_by_shape` function signature to accept `allow_aliases: bool = False`.
   - Use `rules_match(g.rule_id, s.rule_id, allow_aliases=allow_aliases)` when collecting candidate matches.
   - For matched scanner findings, inherit the shape category from the matched gold finding rather than categorizing raw scanner URI before matching. Unmatched scanner findings continue to determine shape from their own URI.
   - Ensure `_finalize` computes non-negative `fp = alerts - matched` and precision/recall correctly.
   - Support `--allow-aliases` flag in the CLI argument parser.
2. Add regression tests in `tests/unit/test_recall_by_shape.py`:
   - Verify matching cross-file gold with relative scanner URI produces `alerts >= 1`, `matched = 1`, and `fp = 0` (no negative FPs).
   - Verify `--allow-aliases` works as expected.
3. Run `pytest tests/unit/test_recall_by_shape.py` and verify 100% tests pass.
4. Commit with message: `fix(recall-by-shape): inherit shape for matched relative URIs and add alias support (#53, #62)`.
