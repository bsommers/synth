# Implementation Tasks: TypeScript Synthetic Vulnerability Corpus

**Feature**: `specs/016-typescript-corpus/spec.md`  
**Status**: In Progress  

## Task List

### Phase 1: Tooling, Taxonomy & Contract Foundation
- [x] **T001**: Update `tools/generate_gold.py` to add `--language typescript` supporting `.ts` files.
- [x] **T002**: Update `corpus/TAXONOMY.md` with TypeScript column (17 applicable classes) and Type-Guard discipline rules.
- [x] **T003**: Create `tests/fixtures/ts_type_guard_over_flagging_scanner.sarif.json` representing naive pattern-matching scanner alerting on safe TypeScript type-guarded idioms.
- [x] **T004**: Author contract test `tests/contract/test_ts_type_guard_discipline.py` testing the 5 type-guard discipline negatives.

### Phase 2: Corpus Authoring (17 CWE Classes)
- [x] **T005**: Author `corpus/typescript/cwe-089-sql-injection/` (3 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T006**: Author `corpus/typescript/cwe-078-os-command-injection/` (3 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T007**: Author `corpus/typescript/cwe-079-cross-site-scripting/` (3 vulns, 2 negatives including type-guard discipline, 1 interproc).
- [x] **T008**: Author `corpus/typescript/cwe-022-path-traversal/` (2 vulns, 2 negatives including type-guard discipline, 1 interproc, 1 crossfile group).
- [x] **T009**: Author `corpus/typescript/cwe-020-improper-input-validation/` (2 vulns, 2 negatives including type-guard discipline, 1 interproc).
- [x] **T010**: Author `corpus/typescript/cwe-094-code-injection/` (2 vulns, 2 negatives including type-guard discipline, 1 interproc, 1 crossfile group).
- [x] **T011**: Author `corpus/typescript/cwe-502-deserialization-of-untrusted-data/` (2 vulns, 2 negatives including type-guard discipline, 1 interproc).
- [x] **T012**: Author `corpus/typescript/cwe-434-unrestricted-file-upload/` (2 vulns, 1 negative, 1 interproc).
- [x] **T013**: Author `corpus/typescript/cwe-918-ssrf/` (2 vulns, 1 negative, 1 interproc).
- [x] **T014**: Author the remaining 8 non-flow classes in `corpus/typescript/` (`cwe-352`, `cwe-862`, `cwe-798`, `cwe-306`, `cwe-287`, `cwe-863`, `cwe-269`, `cwe-276`) — 16 vulns, 8 negatives.

### Phase 3: Gold Generation & Verification
- [x] **T015**: Run `tools/generate_gold.py --language typescript` to produce `corpus/typescript/gold.sarif.json` (50 gold findings).
- [x] **T016**: Update `tests/contract/test_corpus_self_consistency.py` to include `typescript`.
- [x] **T017**: Update `tests/contract/test_gold_files_unchanged.py` with pinned SHA-256 for `corpus/typescript/gold.sarif.json`.
- [x] **T018**: Run `tools/score_codeflows.py` to verify 100% flow fidelity across all 13 depth samples.
- [x] **T019**: Update `corpus/STATUS.md`, `README.md`, `.github/workflows/ci.yml`, and `tools/generate_dashboard.py`.
