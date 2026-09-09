# Implementation Plan: Advanced Sanitizer & Defensive Guard Matrix

**Feature**: `specs/011-sanitizer-matrix/spec.md`  
**Status**: Ready  

## 1. Execution Stages

1. **Stage 1: Author Corpus**: Create 24 defensive guard samples across 4 languages (`corpus/sanitizers/python/`, `javascript/`, `java/`, `go/`), covering all 6 defensive idioms.
2. **Stage 2: Sanitizer Evaluator Tool**: Implement `tools/evaluate_sanitizers.py` to evaluate scanner SARIF against the sanitizer suite and compute resistance metrics.
3. **Stage 3: Dashboard Integration**: Update `tools/generate_dashboard.py` to support visualizing sanitizer resistance scores.
4. **Stage 4: Contract Tests & Fixtures**: Author `tests/fixtures/sanitizer_over_flagging_scanner.sarif.json`, `tests/fixtures/sanitizer_aware_scanner.sarif.json`, and `tests/contract/test_sanitizer_matrix.py`.
5. **Stage 5: CI Integration**: Add `evaluate_sanitizers.py --help` to `.github/workflows/ci.yml` and run all tests.
