# Implementation Tasks: JavaScript Synthetic Vulnerability Corpus

**Feature**: `specs/009-javascript-corpus/spec.md`  
**Status**: Complete  

## Task List

- [x] **T001**: Update `tools/generate_gold.py` to add `--language javascript` supporting `.js`, `.mjs`, `.cjs` files.
- [x] **T002**: Author 37 single-function vulnerable variants and 17 single-function negative samples in `corpus/javascript/cwe-*/`.
- [x] **T003**: Author 5 prototype-discipline negative samples (`negative_2.js` on CWE-020, CWE-022, CWE-079, CWE-094, CWE-502).
- [x] **T004**: Author 9 interprocedural vulnerable variants (`vuln_interproc_1.js`) and 9 interprocedural negative samples (`negative_interproc_1.js`).
- [x] **T005**: Author 4 cross-file vulnerable groups (`vuln_crossfile_1/`) and 4 cross-file negative groups (`negative_crossfile_1/`).
- [x] **T006**: Generate `corpus/javascript/gold.sarif.json` (50 findings) and pin its SHA-256 in `tests/contract/test_gold_files_unchanged.py`.
- [x] **T007**: Add `tests/contract/test_js_prototype_discipline.py` and fixture `tests/fixtures/js_prototype_over_flagging_scanner.sarif.json`.
- [x] **T008**: Update contract tests (`test_corpus_self_consistency.py`, `test_depth_sink_discipline.py`), `corpus/TAXONOMY.md`, and `corpus/STATUS.md`.
- [x] **T009**: Update `.github/workflows/ci.yml` and verify all 240+ unit and contract tests pass.
