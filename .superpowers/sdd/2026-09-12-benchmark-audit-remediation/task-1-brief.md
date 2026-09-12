### Task 1: Fix CWD-Dependent Path Normalization and Dynamic CLI in `tools/generate_gold.py` (#52, #63)

**Files:**
- Modify: `tools/generate_gold.py:188-193,434-466`
- Test: `tests/unit/test_generate_gold.py`

**Interfaces:**
- Consumes: `Path(__file__).resolve().parent.parent` as repo root.
- Produces: Deterministic relative URIs in SARIF output regardless of working directory.

**Requirements:**
1. In `tools/generate_gold.py`, update `_uri_for` so relative paths are always anchored to repository root (`REPO_ROOT = Path(__file__).resolve().parent.parent`), falling back to `Path.cwd()` and then `str(path)` if needed.
2. In `tools/generate_gold.py` CLI parser (`parse_args` / `main`), make `--language` choices dynamically discovered from subdirectories of `corpus/` (excluding `sanitizers`), rather than a static hardcoded tuple.
3. Write a regression test in `tests/unit/test_generate_gold.py` confirming relative URIs are generated regardless of working directory.
4. Verify all tests pass with `pytest tests/unit/test_generate_gold.py` and `pytest tests/contract/test_gold_files_unchanged.py`.
5. Commit your changes with message: `fix(generator): anchor URI generation to repo root and dynamically discover CLI languages (#52, #63)`.
