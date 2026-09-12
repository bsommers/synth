### Task 3: Fix Sanitizer Prefix Matching Asymmetry in `tools/evaluate_sanitizers.py` (#54)

**Files:**
- Modify: `tools/evaluate_sanitizers.py:65-85`
- Test: `tests/contract/test_sanitizer_matrix.py` (or add unit test in `tests/unit/test_evaluate_sanitizers.py`)

**Interfaces:**
- Consumes: Scanner SARIF findings.
- Produces: Correct FP detection for both repo-relative and sanitizer-relative URIs.

**Requirements:**
1. In `tools/evaluate_sanitizers.py`:
   - Normalize candidate comparison paths so that findings emitted relative to repo root (`corpus/sanitizers/python/allowlist_lookup.py`), relative to `corpus/` (`sanitizers/python/allowlist_lookup.py`), or relative to `corpus/sanitizers/` (`python/allowlist_lookup.py`), or single filenames, are accurately matched to their corresponding sanitizer sample path.
   - Prevent false negatives where a scanner inside `corpus/sanitizers` emits `python/allowlist_lookup.py`.
2. Write unit tests verifying that both absolute/repo-relative and suite-relative URIs in scanner SARIF are detected as false positives on sanitizer samples.
3. Verify all tests pass with `pytest tests/contract/test_sanitizer_matrix.py` and any new unit tests.
4. Commit with message: `fix(sanitizers): resolve prefix matching asymmetry for relative scanner paths (#54)`.
