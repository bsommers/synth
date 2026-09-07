# Tasks: CodeFlows Partial-Credit Scoring & ATT&CK/ATLAS Mapping

**Input**: Design documents from `/specs/007-codeflows-partial-credit/` (`plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`)

**Prerequisites**: All Phase 1 design artifacts complete; test suite green (`193 passed`).

**Organization**: Tasks are grouped by phase: Setup, Foundational, followed by one phase per User Story (in priority order P1 → P2 → P3), concluding with Polish & Cross-Cutting Concerns.

## Format: `- [ ] [TaskID] [P?] [Story?] Description with file path`

- **[P]**: Parallelizable (different files, no dependencies on incomplete tasks)
- **[Story]**: `[US1]`, `[US2]`, `[US3]` (maps to user stories in `spec.md`)
- Paths are exact and relative to repository root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Validate initial environment and test fixtures.

- [X] T001 Verify test runner and environment dependencies in `pyproject.toml`
- [X] T002 [P] Create initial test file skeletons for new test suites in `tests/unit/test_score_codeflows.py` and `tests/unit/test_technique_mapping.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core invariants and gold-generation extensions that MUST be complete before user stories begin.

**⚠️ CRITICAL**: No user story implementation can begin until this phase is complete.

- [X] T003 Create `tests/contract/test_evaluate_scanner_unchanged.py` to assert `tools/evaluate_scanner.py` sha256 hash remains unchanged (Principle V gate)
- [X] T004 Add unit tests for `SOURCE: CWE-XXX` marker parsing, validation (1 marker per depth sample, contiguous index, duplicate/mismatched rejection), and `codeFlows` SARIF emission in `tests/unit/test_generate_gold.py`
- [X] T005 Extend `tools/generate_gold.py` to parse `SOURCE: CWE-XXX` markers from depth samples (`vuln_interproc_*`, `vuln_crossfile_*`) and emit `codeFlows` objects on depth-eligible gold findings

**Checkpoint**: Foundation ready — `generate_gold.py` supports `SOURCE:` markers and baseline comparator immutability is locked.

---

## Phase 3: User Story 1 — Score how much of the true flow a scanner actually traced (Priority: P1) 🎯 MVP

**Goal**: Compute flow-fidelity scores for baseline TP findings on depth samples across all six languages, distinguishing scanners that perform dataflow tracking from sink-flaggers.

**Independent Test**: Run `tools/score_codeflows.py` on fixture SARIF files with and without `codeFlows` (e.g. `quickstart.md` Step 4) and verify flow fidelity differentiates them while baseline TP remains identical.

### Tests for User Story 1 (Test-First per Principle IV) ⚠️

> **NOTE: Write these tests FIRST and ensure they FAIL before implementing `tools/score_codeflows.py`**

- [X] T006 [P] [US1] Write test asserting `no_flow_reported` outcome when scanner result lacks `codeFlows` in `tests/unit/test_score_codeflows.py`
- [X] T007 [P] [US1] Write test asserting `flow_matched` outcome when reported `threadFlow` endpoints match gold source and sink within tolerance in `tests/unit/test_score_codeflows.py`
- [X] T008 [P] [US1] Write test asserting `flow_wrong_source` outcome when reported `threadFlow` matches sink but not gold source (e.g. flow stays local to sink function) in `tests/unit/test_score_codeflows.py`
- [X] T009 [P] [US1] Write test asserting multiple `threadFlows` match (`flow_matched`) if ANY candidate path starts at gold source in `tests/unit/test_score_codeflows.py`
- [X] T010 [P] [US1] Write test asserting single-function findings, unmatched findings (FPs), and findings matching source but not sink are excluded from flow-fidelity scoring in `tests/unit/test_score_codeflows.py`
- [X] T011 [P] [US1] Write test asserting CLI options (`--gold`, `--scanner`, `--tolerance`) and exit codes in `tests/unit/test_score_codeflows.py` per `specs/007-codeflows-partial-credit/contracts/cli-score-codeflows.md`

### Implementation for User Story 1

- [X] T012 [US1] Implement SARIF location parsing, sink matching, and Flow Outcome classification (`flow_matched`, `flow_wrong_source`, `no_flow_reported`) in `tools/score_codeflows.py`
- [X] T013 [US1] Implement CLI interface, line tolerance, and output JSON reporting partitioned by shape (`interprocedural`, `cross_file`), by class, and overall in `tools/score_codeflows.py`
- [X] T014 [P] [US1] Add `SOURCE: CWE-XXX` markers to Python depth samples in `corpus/python/`
- [X] T015 [P] [US1] Add `SOURCE: CWE-XXX` markers to Go depth samples in `corpus/go/`
- [X] T016 [P] [US1] Add `SOURCE: CWE-XXX` markers to Java depth samples in `corpus/java/`
- [X] T017 [P] [US1] Add `SOURCE: CWE-XXX` markers to C depth samples in `corpus/c/`
- [X] T018 [P] [US1] Add `SOURCE: CWE-XXX` markers to Rust depth samples in `corpus/rust/`
- [X] T019 [P] [US1] Add `SOURCE: CWE-XXX` markers to Zig depth samples in `corpus/zig/`
- [X] T020 [US1] Regenerate `gold.sarif.json` for all six languages via `tools/generate_gold.py` and update pinned sha256 hashes in `tests/contract/test_gold_files_unchanged.py` (depends on T014-T019)

**Checkpoint**: User Story 1 is functional: `tools/score_codeflows.py` evaluates flow fidelity across all six languages, and gold-vs-gold self-consistency passes (quickstart.md Step 3).

---

## Phase 4: User Story 2 — Map each vulnerability class to its MITRE ATT&CK / ATLAS technique (Priority: P2)

**Goal**: Annotate every corpus CWE class with its MITRE ATT&CK and/or ATLAS technique IDs and aggregate evaluation results by technique.

**Independent Test**: Run `python tools/technique_mapping.py --validate` (`quickstart.md` Step 5) and verify all classes in `corpus/TAXONOMY.md` have valid entries with zero unmapped or malformed IDs.

### Tests for User Story 2

- [X] T021 [P] [US2] Write unit tests in `tests/unit/test_technique_mapping.py` validating Markdown table parsing, syntax checks (`T####[.###]`, `AML.T####`), and validation error detection
- [X] T022 [P] [US2] Write unit tests in `tests/unit/test_score_codeflows.py` verifying `by_technique` section aggregation of TP, FP, and FN counts

### Implementation for User Story 2

- [X] T023 [US2] Author complete CWE-to-technique mapping table in `corpus/TECHNIQUE_MAPPING.md` covering 100% of classes from `corpus/TAXONOMY.md`
- [X] T024 [US2] Implement Markdown table parser, `load_technique_mapping()`, and CLI `--validate` mode in `tools/technique_mapping.py` per `specs/007-codeflows-partial-credit/contracts/cli-technique-mapping.md`
- [X] T025 [US2] Integrate `load_technique_mapping()` into `tools/score_codeflows.py` to output the `by_technique` JSON rollup

**Checkpoint**: User Stories 1 AND 2 are complete: technique validation passes and `tools/score_codeflows.py` outputs both flow fidelity and technique rollups.

---

## Phase 5: User Story 3 — Existing benchmark numbers stay unchanged for scanners with no flow data (Priority: P3)

**Goal**: Prove baseline scoring invariance — ensure existing benchmark results and tools remain bit-for-bit identical when flow data is absent.

**Independent Test**: Run `tests/contract/test_evaluate_scanner_unchanged.py` and verify `tools/evaluate_scanner.py` output on benchmark fixtures matches documented numbers in `docs/SCANNER_COMPARISON.md`.

### Implementation & Verification for User Story 3

- [X] T026 [US3] Run `tests/contract/test_evaluate_scanner_unchanged.py` and `git diff --stat -- tools/evaluate_scanner.py` to confirm zero lines modified
- [X] T027 [US3] Re-score benchmark fixtures using `tools/evaluate_scanner.py` across all languages and assert precision, recall, and F1 remain bit-for-bit identical to `docs/SCANNER_COMPARISON.md`

**Checkpoint**: Invariance verified — baseline comparator is completely unaffected by the new capabilities.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: End-to-end verification, regression testing, and documentation updates.

- [X] T028 [P] Execute and validate all six validation steps in `specs/007-codeflows-partial-credit/quickstart.md`
- [X] T029 Run full pytest test suite across `tests/unit/` and `tests/contract/` confirming 100% pass rate
- [X] T030 [P] Update `docs/PURPOSE.md` and `docs/SCANNER_COMPARISON.md` with usage notes for `tools/score_codeflows.py` and `corpus/TECHNIQUE_MAPPING.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately.
- **Foundational (Phase 2)**: Depends on Phase 1 — BLOCKS all user story implementation.
- **User Story 1 (Phase 3)**: Depends on Phase 2 completion.
- **User Story 2 (Phase 4)**: Depends on Phase 2 completion (can run in parallel with US1 or sequentially). Integration task T025 depends on T013 and T024.
- **User Story 3 (Phase 5)**: Depends on Phase 3 and Phase 4 completion (verifies final state against baseline).
- **Polish (Phase 6)**: Depends on all user stories (Phases 3-5) being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Independent of US2. Requires T003-T005 (Phase 2).
- **User Story 2 (P2)**: Mapping table T023 and loader T024 are independent of US1. Integrating into `tools/score_codeflows.py` (T025) integrates with T013.
- **User Story 3 (P3)**: Validates that baseline outputs did not change after US1 and US2.

### Within Each User Story

- Principle IV applies: tests MUST be written and fail before implementation code lands.
- Corpus marker additions (T014-T019) must be completed before regenerating gold files (T020).
- Technique mapping table (T023) authored before loader validation (T024).

---

## Parallel Execution Opportunities

- **Phase 1**: T001 and T002 can run in parallel.
- **Phase 2**: T003 and T004 can run in parallel.
- **Phase 3 (Tests)**: T006, T007, T008, T009, T010, T011 can all be authored in parallel.
- **Phase 3 (Corpus Markers)**: T014 (Python), T015 (Go), T016 (Java), T017 (C), T018 (Rust), T019 (Zig) can all proceed in parallel across languages.
- **Phase 4**: T021 (unit tests) and T023 (mapping table authoring) can run in parallel.
- **Phase 6**: T028 (quickstart validation) and T030 (documentation updates) can run in parallel.

---

## Parallel Example: User Story 1

```bash
# Author test cases for flow scoring in parallel:
Task: "Write test asserting no_flow_reported outcome in tests/unit/test_score_codeflows.py"
Task: "Write test asserting flow_matched outcome in tests/unit/test_score_codeflows.py"
Task: "Write test asserting flow_wrong_source outcome in tests/unit/test_score_codeflows.py"

# Add SOURCE: markers across language corpora in parallel:
Task: "Add SOURCE: markers to Python depth samples in corpus/python/"
Task: "Add SOURCE: markers to Go depth samples in corpus/go/"
Task: "Add SOURCE: markers to Java depth samples in corpus/java/"
Task: "Add SOURCE: markers to C depth samples in corpus/c/"
Task: "Add SOURCE: markers to Rust depth samples in corpus/rust/"
Task: "Add SOURCE: markers to Zig depth samples in corpus/zig/"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (T003-T005)
3. Complete Phase 3: User Story 1 (T006-T020)
4. **STOP and VALIDATE**: Run `quickstart.md` Steps 1-4. Confirm gold-vs-gold self-consistency and sink-flagger discrimination.

### Incremental Delivery

1. Setup + Foundational ready → `generate_gold.py` supports `SOURCE:` markers.
2. User Story 1 ready → Flow fidelity scoring active across all six languages (MVP).
3. User Story 2 ready → Technique mapping table authored, validated, and integrated into JSON rollup.
4. User Story 3 ready → Bit-for-bit baseline scoring invariance confirmed.
5. Polish complete → Full quickstart scenarios and regression test suite green.
