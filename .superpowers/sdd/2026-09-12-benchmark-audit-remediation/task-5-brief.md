### Task 5: Add SARIF `uriBaseId` Resolution & Suffix Collision Fixes in Comparators (#59, #60, #61)

**Files:**
- Modify: `tools/evaluate_scanner.py:33-41,70-80`
- Modify: `tools/export_blinded.py:96-100`
- Test: `tests/unit/test_evaluate_scanner.py`, `tests/unit/test_export_blinded.py`

**Interfaces:**
- Consumes: SARIF files with `uriBaseId` and `run.originalUriBaseIds`.
- Produces: Correct normalized URIs and exact path matching without suffix collisions.

**Requirements:**
1. In `tools/evaluate_scanner.py`:
   - In `normalize_uri`: change `idx = uri.find("corpus/")` to `idx = uri.rfind("corpus/")` to anchor to innermost `corpus/`.
   - In `extract_findings_from_sarif`: parse `run.originalUriBaseIds` and resolve `phys_loc.get("artifactLocation", {}).get("uriBaseId")` by prepending the base URI when present before passing to `normalize_uri`.
2. In `tools/export_blinded.py`:
   - In finding matching loop (line 96), ensure suffix matching respects path boundaries:
     `gf.uri == norm_rel_uri or norm_rel_uri.endswith("/" + gf.uri) or gf.uri.endswith("/" + norm_rel_uri)`.
3. Add unit tests in `tests/unit/test_evaluate_scanner.py` and `tests/unit/test_export_blinded.py`.
4. Run `pytest tests/unit/test_evaluate_scanner.py tests/unit/test_export_blinded.py` and verify all tests pass.
5. Commit with message: `fix(comparator): support SARIF uriBaseId resolution, rfind corpus anchoring, and boundary URI matching (#59, #60, #61)`.
