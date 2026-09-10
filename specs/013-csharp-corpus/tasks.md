# Implementation Tasks: C# / .NET Synthetic Vulnerability Corpus

**Feature**: `specs/013-csharp-corpus/spec.md`  
**Status**: Complete  

## Task List

### Phase 1: Tooling & Contract Foundation
- [x] **T001**: Update `tools/generate_gold.py` to support `--language csharp` (`.cs` file extensions and `//` comments).
- [x] **T002**: Update `corpus/TAXONOMY.md` with C# column (20 applicable classes) and Safe API discipline rules.
- [x] **T003**: Create `tests/fixtures/csharp_over_flagging_scanner.sarif.json` representing naive pattern-matching scanner alerting on safe C# idioms.
- [x] **T004**: Author contract test `tests/contract/test_csharp_discipline.py` testing the 5 safe API discipline negatives.

### Phase 2: Corpus Authoring (20 CWE Classes)
- [x] **T005**: Author `corpus/csharp/cwe-089-sql-injection/` (3 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T006**: Author `corpus/csharp/cwe-078-os-command-injection/` (3 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T007**: Author `corpus/csharp/cwe-079-cross-site-scripting/` (3 vulns, 1 negative, 1 interproc).
- [x] **T008**: Author `corpus/csharp/cwe-022-path-traversal/` (2 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T009**: Author `corpus/csharp/cwe-502-deserialization-of-untrusted-data/` (2 vulns, 2 negatives, 1 interproc).
- [x] **T010**: Author `corpus/csharp/cwe-020-improper-input-validation/` (2 vulns, 2 negatives, 1 interproc).
- [x] **T011**: Author `corpus/csharp/cwe-094-code-injection/` (2 vulns, 1 negative, 1 interproc, 1 crossfile group).
- [x] **T012**: Author `corpus/csharp/cwe-190-integer-overflow/` (2 vulns, 1 negative, 1 interproc).
- [x] **T013**: Author `corpus/csharp/cwe-434-unrestricted-file-upload/` (2 vulns, 1 negative, 1 interproc).
- [x] **T014**: Author `corpus/csharp/cwe-918-ssrf/` (2 vulns, 1 negative, 1 interproc).
- [x] **T015**: Author the remaining 10 non-flow classes in `corpus/csharp/` (`cwe-352`, `cwe-862`, `cwe-476`, `cwe-287`, `cwe-798`, `cwe-306`, `cwe-362`, `cwe-269`, `cwe-863`, `cwe-276`) — 20 vulns, 10 negatives.

### Phase 3: Gold Generation & Verification
- [x] **T016**: Run `tools/generate_gold.py --language csharp` to produce `corpus/csharp/gold.sarif.json` (verifying exactly 57 gold findings).
- [x] **T017**: Update `tests/contract/test_corpus_self_consistency.py` to include `csharp`.
- [x] **T018**: Update `tests/contract/test_gold_files_unchanged.py` with pinned SHA-256 for `corpus/csharp/gold.sarif.json`.
- [x] **T019**: Run `tools/score_codeflows.py` to verify 100% flow fidelity across all 14 depth samples.
- [x] **T020**: Update `corpus/STATUS.md`, `README.md`, `.github/workflows/ci.yml`, and `tools/generate_dashboard.py` corpus summary.
