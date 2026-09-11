# Implementation Tasks: PHP 8.x Modern Web Synthetic Vulnerability Corpus

**Feature**: `specs/017-php-corpus/spec.md`  
**Status**: In Progress  

## Task List

### Phase 1: Tooling, Taxonomy & Contract Foundation
- [x] **T001**: Update `tools/generate_gold.py` to add `--language php` supporting `.php` files.
- [x] **T002**: Update `corpus/TAXONOMY.md` with PHP column (17 applicable classes) and PHP discipline rules (`requires_php_discipline_negative` for CWE-089, CWE-078, CWE-079, CWE-022, CWE-502).
- [x] **T003**: Create `tests/fixtures/php_discipline_over_flagging_scanner.sarif.json` representing naive pattern-matching scanner alerting on safe PHP defensive idioms.
- [x] **T004**: Author contract test `tests/contract/test_php_discipline.py` testing the 5 PHP discipline negatives.

### Phase 2: Corpus Authoring (17 CWE Classes)
- [x] **T005**: Author `corpus/php/cwe-089-sql-injection/` (3 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T006**: Author `corpus/php/cwe-078-os-command-injection/` (3 vulns, 2 negatives, 1 interproc, 1 crossfile group).
- [x] **T007**: Author `corpus/php/cwe-079-cross-site-scripting/` (3 vulns, 2 negatives including discipline, 1 interproc).
- [x] **T008**: Author `corpus/php/cwe-020-improper-input-validation/` (2 vulns, 1 negative, 1 interproc).
- [x] **T009**: Author `corpus/php/cwe-022-path-traversal/` (2 vulns, 2 negatives including discipline, 1 interproc, 1 crossfile group).
- [x] **T010**: Author `corpus/php/cwe-094-code-injection/` (2 vulns, 1 negative, 1 interproc, 1 crossfile group).
- [x] **T011**: Author `corpus/php/cwe-502-deserialization-of-untrusted-data/` (2 vulns, 2 negatives including discipline, 1 interproc).
- [x] **T012**: Author `corpus/php/cwe-434-unrestricted-file-upload/` (2 vulns, 1 negative, 1 interproc).
- [x] **T013**: Author `corpus/php/cwe-918-ssrf/` (2 vulns, 1 negative, 1 interproc).
- [x] **T014**: Author the remaining 8 non-flow classes in `corpus/php/` (`cwe-352`, `cwe-862`, `cwe-798`, `cwe-306`, `cwe-287`, `cwe-863`, `cwe-269`, `cwe-276`) — 16 vulns, 8 negatives.

### Phase 3: Gold Generation & Verification
- [x] **T015**: Run `tools/generate_gold.py --language php` to produce `corpus/php/gold.sarif.json` (50 gold findings).
- [x] **T016**: Update `tests/contract/test_corpus_self_consistency.py` to include `php` (17 classes).
- [x] **T017**: Update `tests/contract/test_depth_sink_discipline.py` with `php` and `.php`.
- [x] **T018**: Update `tests/contract/test_gold_files_unchanged.py` with pinned SHA-256 for `corpus/php/gold.sarif.json`.
- [x] **T019**: Run `tools/score_codeflows.py` to verify 100% flow fidelity across all 13 depth samples.
- [x] **T020**: Update `corpus/STATUS.md`, `tools/generate_badges.py`, and `tools/generate_dashboard.py`.
