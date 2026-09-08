# Implementation Tasks: C++ Synthetic Vulnerability Corpus

**Feature**: `specs/008-cpp-corpus/spec.md` | **Plan**: `specs/008-cpp-corpus/plan.md`

## Phase 1: Setup

- [X] T001 Initialize C++ corpus directory structure at `corpus/cpp/`
- [X] T002 Update `tools/generate_gold.py` `--language` choices to include `cpp` per `specs/008-cpp-corpus/contracts/cli-generate-cpp-addendum.md`

## Phase 2: Foundational Tasks

- [X] T003 Update `corpus/TAXONOMY.md` to add C++ column and `requires_raii_discipline_negative` column
- [X] T004 Update `tests/contract/test_corpus_self_consistency.py` to include `"cpp"` in the parametrized languages

## Phase 3: User Story 1 - C++ Corpus Parity with Taxonomy (Priority: P1) 🎯 MVP

- [X] T005 [P] [US1] Author vulnerable and negative samples for CWE-079 Cross-Site Scripting in `corpus/cpp/cwe-079-cross-site-scripting/`
- [X] T006 [P] [US1] Author vulnerable and negative samples for CWE-089 SQL Injection in `corpus/cpp/cwe-089-sql-injection/`
- [X] T007 [P] [US1] Author vulnerable and negative samples for CWE-078 OS Command Injection in `corpus/cpp/cwe-078-os-command-injection/`
- [X] T008 [P] [US1] Author vulnerable and negative samples for CWE-020 Improper Input Validation in `corpus/cpp/cwe-020-improper-input-validation/`
- [X] T009 [P] [US1] Author vulnerable and negative samples for CWE-022 Path Traversal in `corpus/cpp/cwe-022-path-traversal/`
- [X] T010 [P] [US1] Author vulnerable and negative samples for CWE-352 CSRF in `corpus/cpp/cwe-352-csrf/`
- [X] T011 [P] [US1] Author vulnerable and negative samples for CWE-434 Unrestricted File Upload in `corpus/cpp/cwe-434-unrestricted-file-upload/`
- [X] T012 [P] [US1] Author vulnerable and negative samples for CWE-862 Missing Authorization in `corpus/cpp/cwe-862-missing-authorization/`
- [X] T013 [P] [US1] Author vulnerable and negative samples for CWE-287 Improper Authentication in `corpus/cpp/cwe-287-improper-authentication/`
- [X] T014 [P] [US1] Author vulnerable and negative samples for CWE-798 Hardcoded Credentials in `corpus/cpp/cwe-798-hardcoded-credentials/`
- [X] T015 [P] [US1] Author vulnerable and negative samples for CWE-918 SSRF in `corpus/cpp/cwe-918-ssrf/`
- [X] T016 [P] [US1] Author vulnerable and negative samples for CWE-306 Missing Auth for Critical Function in `corpus/cpp/cwe-306-missing-authentication-critical-function/`
- [X] T017 [P] [US1] Author vulnerable and negative samples for CWE-362 Race Condition in `corpus/cpp/cwe-362-race-condition/`
- [X] T018 [P] [US1] Author vulnerable and negative samples for CWE-269 Improper Privilege Management in `corpus/cpp/cwe-269-improper-privilege-management/`
- [X] T019 [P] [US1] Author vulnerable and negative samples for CWE-094 Code Injection in `corpus/cpp/cwe-094-code-injection/`
- [X] T020 [P] [US1] Author vulnerable and negative samples for CWE-863 Incorrect Authorization in `corpus/cpp/cwe-863-incorrect-authorization/`
- [X] T021 [P] [US1] Author vulnerable and negative samples for CWE-276 Incorrect Default Permissions in `corpus/cpp/cwe-276-incorrect-default-permissions/`

## Phase 4: User Story 2 - Memory Safety, Lifetime & Modern C++ Hazards (Priority: P2)

- [X] T022 [P] [US2] Author vulnerable and negative samples for CWE-787 Out-of-bounds Write in `corpus/cpp/cwe-787-out-of-bounds-write/`
- [X] T023 [P] [US2] Author vulnerable and negative samples for CWE-125 Out-of-bounds Read in `corpus/cpp/cwe-125-out-of-bounds-read/`
- [X] T024 [P] [US2] Author vulnerable and negative samples for CWE-416 Use After Free in `corpus/cpp/cwe-416-use-after-free/`
- [X] T025 [P] [US2] Author vulnerable and negative samples for CWE-476 NULL Pointer Dereference in `corpus/cpp/cwe-476-null-pointer-dereference/`
- [X] T026 [P] [US2] Author vulnerable and negative samples for CWE-190 Integer Overflow in `corpus/cpp/cwe-190-integer-overflow/`
- [X] T027 [P] [US2] Author vulnerable and negative samples for CWE-502 Deserialization in `corpus/cpp/cwe-502-deserialization-of-untrusted-data/`

## Phase 5: User Story 3 - RAII & Smart-Pointer False-Positive Discipline (Priority: P3)

- [X] T028 [US3] Author RAII discipline negative samples (`negative_2.cpp`) for CWE-787, CWE-125, CWE-416, CWE-476, and CWE-502
- [X] T029 [US3] Create test fixture `tests/fixtures/cpp_raii_over_flagging_scanner.sarif.json`
- [X] T030 [US3] Implement contract test `tests/contract/test_cpp_raii_discipline.py`

## Phase 6: User Story 4 - Interprocedural & Cross-File Depth Coverage with Flow Fidelity (Priority: P2)

- [X] T031 [P] [US4] Author interprocedural depth samples (`vuln_interproc_1.cpp`, `negative_interproc_1.cpp`) with `SOURCE:` markers for all 12 flow-bearing classes
- [X] T032 [P] [US4] Author cross-file depth sample groups (`vuln_crossfile_1/`, `negative_crossfile_1/`) with `SOURCE:` markers for CWE-022, CWE-078, CWE-089, CWE-787

## Phase 7: User Story 5 - Tooling Integration & Regression Protection (Priority: P1)

- [X] T033 [US5] Generate `corpus/cpp/gold.sarif.json` using `python tools/generate_gold.py --language cpp` and verify structural validity
- [X] T034 [US5] Pin sha256 hash of `corpus/cpp/gold.sarif.json` in `tests/contract/test_gold_files_unchanged.py`
- [X] T035 [US5] Update `corpus/TECHNIQUE_MAPPING.md` to include C++ technique mappings
- [X] T036 [US5] Update `corpus/STATUS.md` to record completion of C++ rollout

## Phase 8: Polish & Verification

- [X] T037 Run full test suite (`pytest`) verifying 100% green pass across all unit and contract tests
- [X] T038 Verify gold self-consistency with `tools/evaluate_scanner.py` and flow-fidelity with `tools/score_codeflows.py`
