# Implementation Tasks: Advanced Sanitizer & Defensive Guard Matrix

**Feature**: `specs/011-sanitizer-matrix/spec.md`  
**Status**: Complete  

## Task List

- [x] **T001**: Author 24 sanitizer defense samples across Python, JavaScript, Java, and Go in `corpus/sanitizers/`.
- [x] **T002**: Implement `tools/evaluate_sanitizers.py` calculating sanitizer resistance and false-positive rates.
- [x] **T003**: Create test fixtures (`tests/fixtures/sanitizer_over_flagging_scanner.sarif.json` and `tests/fixtures/sanitizer_aware_scanner.sarif.json`).
- [x] **T004**: Author `tests/contract/test_sanitizer_matrix.py` verifying sink presence, 0 gold findings, and attributable false positive scoring.
- [x] **T005**: Update `tools/generate_dashboard.py` and `.github/workflows/ci.yml`.
