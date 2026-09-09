# Implementation Plan: JavaScript Synthetic Vulnerability Corpus

**Feature**: `specs/009-javascript-corpus/spec.md`  
**Status**: Ready for Execution  

## 1. Plan Overview

Add JavaScript as the 8th supported language in the Synth synthetic vulnerability corpus with full parity across single-function, interprocedural, and cross-file depth shapes, deterministic gold SARIF generation, and prototype-discipline negative testing.

---

## 2. Work Breakdown Structure (Phases & Waves)

### Phase 1: Tooling & Generator Support
- Update `tools/generate_gold.py` to accept `--language javascript`, recognizing `.js`, `.mjs`, `.cjs` source files and `// GOLD:` / `// SOURCE:` comment markers.
- Update `tests/unit/test_generate_gold.py` to include JavaScript language parameter validation.

### Phase 2: JavaScript Corpus Authoring
- Author all 17 applicable CWE Top 25 directories in `corpus/javascript/cwe-*/`:
  - 37 single-function vulnerable variants (3 variants for CWE-079, CWE-089, CWE-078; 2 variants for the remaining 14 classes).
  - 17 single-function negative samples (`negative_1.js`).
  - 5 prototype-discipline negative samples (`negative_2.js` in CWE-020, CWE-022, CWE-079, CWE-094, CWE-502).
  - 9 interprocedural vulnerable variants (`vuln_interproc_1.js` with `// SOURCE:` and `// GOLD:`).
  - 9 interprocedural negative samples (`negative_interproc_1.js` with sanitizer functions).
  - 4 cross-file vulnerable groups (`vuln_crossfile_1/handler.js`, `vuln_crossfile_1/sink.js`).
  - 4 cross-file negative groups (`negative_crossfile_1/handler.js`, `negative_crossfile_1/sink.js`).

### Phase 3: Gold Generation & Contract Testing
- Run `python tools/generate_gold.py --language javascript` and generate `corpus/javascript/gold.sarif.json`.
- Add contract test `tests/contract/test_js_prototype_discipline.py` with mock over-flagging scanner fixture (`tests/fixtures/js_prototype_over_flagging_scanner.sarif.json`).
- Update `tests/contract/test_corpus_self_consistency.py`, `test_gold_files_unchanged.py`, `test_depth_sink_discipline.py`.
- Update `corpus/TAXONOMY.md` and `corpus/STATUS.md`.

### Phase 4: CI/CD & Verification
- Update `.github/workflows/ci.yml` matrix checks to include `javascript`.
- Verify full test suite (`python -m pytest tests/ -v`).
