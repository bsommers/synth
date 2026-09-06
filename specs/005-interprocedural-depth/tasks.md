---

description: "Task list for feature implementation"
---

# Tasks: Inter-procedural and Cross-File Corpus Depth

**Input**: Design documents from `/specs/005-interprocedural-depth/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md (all present)

**Tests**: Unlike `002`/`003`/`004` — which added a language and changed one CLI choices list — this
feature changes `tools/generate_gold.py`'s **logic** (first since `001`) and adds a new
metric-computing tool. Per research.md §9 and the Constitution Check, red-green-refactor applies to
both: `recall_by_shape.py` computes a metric so Principle IV applies directly, and the generator's
collection logic determines what lands in the gold file, which *is* ground truth under Principle I.
Test tasks below are **mandatory**, not optional, and must fail before their implementation task lands.

**Organization**: Tasks are grouped by user story. US1 = inter-procedural samples (MVP), US2 =
cross-file samples, US3 = Path-Sanitized Negative discipline.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: US1 / US2 / US3 — Phase 3-5 tasks only
- File paths are exact and relative to the repository root.

## ⚠️ Three standing rules for this feature

1. **`tools/evaluate_scanner.py` MUST NOT be modified.** The entire design rests on the baseline
   scoring path being untouched (research.md §1; constitution Principle V). If a task seems to
   require editing the comparator, the sink-only gold decision has been abandoned — stop and revisit
   the plan rather than patching around it.
2. **The variant-count check MUST NOT be modified.** Depth samples are a separate category and are
   never counted as variants (research.md §3). An earlier draft relaxed this check; it was dropped
   after testing showed it unnecessary. If a task appears to need `==` → `>=`, a depth sample has
   been misnamed as `vuln_variant_<N>`.
3. **Phases are strictly sequential** (US1 → US2 → US3), per FR-011.

---

## Phase 1: Setup — pin the baseline

- [X] T001 Write `tests/contract/test_gold_files_unchanged.py`: assert the exact content hash of all
      six existing `corpus/<lang>/gold.sarif.json` files, captured from the current committed state.
      A cheap regression net for SC-006. Python's hash is updated deliberately, once, in T043; the
      other five must never change. (This is no longer load-bearing — the five non-pilot corpora are
      untouched by construction now that the contract change was dropped — but it is nearly free.)

---

## Phase 2: Foundational (Blocking Prerequisites)

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

### Generator learns the two new shapes (research.md §4)

- [X] T002 [P] Write failing unit tests in `tests/unit/test_generate_gold.py`: (a) a
      `vuln_interproc_N.<ext>` file is collected and yields a finding — fails today, since it matches
      no existing pattern; (b) a `negative_interproc_N.<ext>` file is collected as a negative and must
      carry no marker; (c) a `vuln_crossfile_N/` directory with exactly one marker across its files
      yields exactly ONE finding, in the marker's file; (d) a group with markers in two files is
      REJECTED; (e) a `negative_crossfile_N/` group with any marker is REJECTED; (f) a one-file
      `vuln_crossfile_N/` group is REJECTED (not cross-file); (g) **the existing variant-count check
      is unaffected** — a class with 2 `vuln_variant` files plus any number of depth samples still
      passes, and one with 1 `vuln_variant` file still fails. Red before green.
- [X] T003 In `tools/generate_gold.py`, implement collection for the new shapes per
      `contracts/corpus-layout-depth-addendum.md` §2-§3. Collect `vuln_interproc_(\d+)` /
      `negative_interproc_(\d+)` files and walk `vuln_crossfile_(\d+)/` / `negative_crossfile_(\d+)/`
      groups **as a separate category**, never added to the collection the variant-count check
      operates on. Enforce exactly one marker per vulnerable group, zero per negative group, and a
      two-file minimum. Emit exactly one finding per vulnerable group, at the marker's file and
      line+1. Use `sorted()` traversal so output never depends on filesystem ordering (Principle II).
      Leave the variant-count check and `_load_needs_3rd_variant` **untouched**. Depends on: T002.
- [X] T004 Verify: T002's tests pass, T001 still passes (all six gold files byte-identical — Python's
      too, since no depth sample exists yet), full suite green. Depends on: T003.

### New tool: per-shape recall (research.md §8a)

- [X] T005 [P] Write failing unit tests in `tests/unit/test_recall_by_shape.py`: findings partition
      correctly into `single_function` / `interprocedural` / `cross_file` by path pattern; recall is
      computed per partition; a per-class breakdown is available so the class set can be held fixed
      when comparing shapes; empty partitions report cleanly rather than dividing by zero. Red first.
- [X] T006 Implement `tools/recall_by_shape.py` per `contracts/corpus-layout-depth-addendum.md` §5:
      `--gold` and `--scanner` arguments, JSON on stdout, non-zero exit with a stderr message on
      error (Principle III). Reuse `evaluate_scanner.py`'s matching by importing it — **do not edit
      it**. Depends on: T005.
- [X] T007 Verify T005's tests pass and the full suite is green. Depends on: T006.

### Taxonomy: record which classes bear a flow (research.md §5)

- [X] T008 Add an `is_flow_bearing` column to `corpus/TAXONOMY.md` for every class row
      (`data-model.md`). `true` where the flaw is an untrusted source reaching a dangerous sink;
      `false` otherwise, with the specific reason recorded on every `false` row — a **missing check**
      (CWE-352, 862, 287, 306, 863), a **hardcoded constant** (CWE-798, 276), or an **ordering
      error** (CWE-269). Add a paragraph above the table noting this column is deliberately
      language-independent, unlike the three per-language boundary flags, because whether a weakness
      consists of a data flow is a property of the weakness rather than of any language's expression
      of it. Note that CWE-434 is the borderline call and is included, since the uploaded filename
      genuinely flows to a filesystem sink. **Change no existing column or value.**

**Checkpoint**: The generator understands both new shapes, per-shape recall is measurable, the
taxonomy records eligibility, and all six corpora are provably unchanged. Authoring may begin.

---

## Phase 3: User Story 1 - Inter-procedural Samples (Priority: P1) 🎯 MVP

**Goal**: Every flow-bearing Python class gains a sample whose untrusted source reaches its sink
through at least one intermediate function in the same file.

**Independent Test**: quickstart.md steps 2, 3, 5, and 8.

Each task authors one `vuln_interproc_1.py`: an untrusted value enters at one function, passes
through at least one intermediate function, and reaches the sink in a third. The `# GOLD: CWE-XXX`
marker sits on the line above the sink only.

- [X] T009 [P] [US1] `corpus/python/cwe-089-sql-injection/vuln_interproc_1.py`
- [X] T010 [P] [US1] `corpus/python/cwe-078-os-command-injection/vuln_interproc_1.py`
- [X] T011 [P] [US1] `corpus/python/cwe-079-cross-site-scripting/vuln_interproc_1.py`
- [X] T012 [P] [US1] `corpus/python/cwe-022-path-traversal/vuln_interproc_1.py`
- [X] T013 [P] [US1] `corpus/python/cwe-502-deserialization-of-untrusted-data/vuln_interproc_1.py`
- [X] T014 [P] [US1] `corpus/python/cwe-918-ssrf/vuln_interproc_1.py`
- [X] T015 [P] [US1] `corpus/python/cwe-094-code-injection/vuln_interproc_1.py`
- [X] T016 [P] [US1] `corpus/python/cwe-020-improper-input-validation/vuln_interproc_1.py`
- [X] T017 [P] [US1] `corpus/python/cwe-434-unrestricted-file-upload/vuln_interproc_1.py`
- [X] T018 [US1] Run `python tools/generate_gold.py --language python`; confirm 9 new findings
      (37 → 46) and the five non-pilot gold files still byte-identical. Depends on: T009-T017.
- [X] T019 [US1] Create `tests/fixtures/python_single_function_scanner.sarif.json` — reports every
      `vuln_variant_*` finding correctly and **nothing** for any `vuln_interproc_*` sample.
      Depends on: T018.
- [X] T020 [US1] Validate SC-003 with `tools/recall_by_shape.py`: T019's fixture scores near 1.0 on
      `single_function` and **0.0** on `interprocedural`. Complete quickstart.md steps 2, 3, 5, 8.
      Do **not** update `corpus/STATUS.md` yet. Depends on: T018, T019, T006.

**Checkpoint**: The corpus discriminates on inter-procedural depth (MVP delivered). US2 may begin.

---

## Phase 4: User Story 2 - Cross-File Samples (Priority: P2)

**Goal**: Four classes gain a sample whose untrusted source and sink live in different files.

**Do not start before**: T020 (US1 checkpoint).

**Independent Test**: quickstart.md steps 4 and 6.

Each task authors one `vuln_crossfile_1/` directory with two files: a handler where the untrusted
value enters, and a module containing the sink. Exactly one marker, in the sink file
(`contracts/corpus-layout-depth-addendum.md` §3). Exactly one source-to-sink path (FR-012).

- [X] T021 [P] [US2] `corpus/python/cwe-089-sql-injection/vuln_crossfile_1/` — `handler.py` +
      `database.py` (sink).
- [X] T022 [P] [US2] `corpus/python/cwe-078-os-command-injection/vuln_crossfile_1/` — `handler.py` +
      `shell.py` (sink).
- [X] T023 [P] [US2] `corpus/python/cwe-079-cross-site-scripting/vuln_crossfile_1/` — `handler.py` +
      `render.py` (sink).
- [X] T024 [P] [US2] `corpus/python/cwe-022-path-traversal/vuln_crossfile_1/` — `handler.py` +
      `storage.py` (sink).
- [X] T025 [US2] Regenerate gold; confirm 4 new findings (46 → 50), each in its group's sink file and
      **not** the source file. Depends on: T021-T024.
- [X] T026 [US2] Create `tests/fixtures/python_single_file_scanner.sarif.json` — reports every
      single-file finding (including inter-procedural ones, which are within one file) but
      **nothing** for any cross-file group. Depends on: T025.
- [X] T027 [US2] Validate SC-004: T026's fixture records a false negative for every cross-file sample
      and only those; `recall_by_shape` shows `cross_file` at 0.0 while `interprocedural` stays near
      1.0. Complete quickstart.md steps 4 and 6. Depends on: T025, T026.

**Checkpoint**: Cross-file capability is measured. US3 may begin.

---

## Phase 5: User Story 3 - Path-Sanitized Negatives (Priority: P3)

**Goal**: Prove a scanner cannot score well merely by flagging every flow that reaches a sink — the
thing that keeps the sink-only gold design (research.md §1) honest.

**Do not start before**: T027 (US2 checkpoint).

**Independent Test**: quickstart.md steps 7 and 7a.

Each task authors one `negative_interproc_1.py`: an untrusted value genuinely crosses a function
boundary toward the sink, neutralized by a sanitizer on the path. **Two rules, both asserted by
T040:** the flow must remain present (removing it degenerates the sample into an ordinary negative),
and the sanitizer must sit in a **different function from the sink** (FR-007a) — an adjacent
sanitizer is defeatable by local pattern matching, which is exactly what this sample must not allow.

- [X] T028 [P] [US3] `corpus/python/cwe-089-sql-injection/negative_interproc_1.py` — parameterized
      query built in the intermediate function, executed in the sink function.
- [X] T029 [P] [US3] `corpus/python/cwe-078-os-command-injection/negative_interproc_1.py`
- [X] T030 [P] [US3] `corpus/python/cwe-079-cross-site-scripting/negative_interproc_1.py`
- [X] T031 [P] [US3] `corpus/python/cwe-022-path-traversal/negative_interproc_1.py`
- [X] T032 [P] [US3] `corpus/python/cwe-502-deserialization-of-untrusted-data/negative_interproc_1.py`
- [X] T033 [P] [US3] `corpus/python/cwe-918-ssrf/negative_interproc_1.py`
- [X] T034 [P] [US3] `corpus/python/cwe-094-code-injection/negative_interproc_1.py`
- [X] T035 [P] [US3] `corpus/python/cwe-020-improper-input-validation/negative_interproc_1.py`
- [X] T036 [P] [US3] `corpus/python/cwe-434-unrestricted-file-upload/negative_interproc_1.py`
- [X] T037 [US3] Regenerate gold; confirm the finding count is **unchanged** at 50 — negatives
      contribute none. Depends on: T028-T036.
- [X] T038 [US3] Create `tests/fixtures/python_flow_over_flagging_scanner.sarif.json` — follows flows
      but ignores sanitizers: reports every depth finding correctly **and** a finding for every
      Path-Sanitized Negative. Depends on: T037.
- [X] T039 [US3] Create `tests/fixtures/python_sink_only_scanner.sarif.json` (SC-009) — reports every
      sink and follows nothing: it therefore reports **every** gold finding, including cross-file
      ones, plus a finding for every Path-Sanitized Negative. This fixture exists to quantify the
      design's limit, not to be defeated by it. Depends on: T037.
- [X] T040 [US3] Write `tests/contract/test_python_path_sanitized_discipline.py`, mirroring
      `test_c_dangerous_function_discipline.py`: (a) no Path-Sanitized Negative has a gold finding;
      (b) T038's fixture yields `False_Positives > 0`, every one attributable to a Path-Sanitized
      Negative and nothing else; (c) **each Path-Sanitized Negative still contains the
      boundary-crossing flow** — the sanitized sample must call across a function boundary rather
      than inlining everything; (d) **the sanitizer is not in the sink's function** (FR-007a) — assert
      the sanitizing call and the sink call appear in different function bodies, so a future edit that
      pulls them together fails loudly. Depends on: T038.
- [X] T041 [US3] Audit every flow-bearing class on disk: each has exactly one
      `negative_interproc_1.py`, and no class with `is_flow_bearing: false` carries any depth sample
      (FR-006). Complete quickstart.md steps 7 and 7a. Depends on: T039, T040.

**Checkpoint**: All three user stories pass. The sink-only design is proven honest and its limit is
measured.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T042 Update `tests/contract/test_corpus_self_consistency.py`'s expected Python counts (37 → 50
      findings; classes unchanged at 17). Depends on: T037.
- [X] T043 Update `tests/contract/test_gold_files_unchanged.py` (T001) with Python's new hash —
      deliberately, once, with a comment recording that this is the only sanctioned change to that pin
      in this feature and the other five must remain untouched. Depends on: T037.
- [X] T044 Update `docs/SCANNER_COMPARISON.md` with two additions (SC-003, SC-009). First, a
      per-shape recall breakdown for the real scanners already documented there — attempt live
      Semgrep and Bandit runs over `corpus/python/`; if either tool is unavailable in this
      environment, record the per-shape table from the fixtures and mark the real-scanner row
      explicitly as pending rather than implying it was measured. Second, a row for the sink-only
      scanner (T039) recording that it achieves **full recall on every shape** and is separated from
      genuine flow analysis **only by precision** — the honest, published limit of the sink-only gold
      design, with a pointer to the deferred `codeFlows` work as what would change it. Depends on: T041.
- [X] T045 [P] Update `corpus/README.md`: document the three depth shapes and their naming, note that
      a cross-file group is one logical sample carrying one finding at its sink, and state that depth
      samples do not count toward a class's variant requirement. Depends on: T041.
- [X] T046 [P] Append a depth-rollout line to `corpus/STATUS.md` recording Python's depth coverage,
      distinct from its existing language-completion line. Depends on: T041.
- [X] T047 [P] Update the root `README.md`: refresh the pytest count, note the Python corpus now
      includes inter-procedural and cross-file samples, mention `tools/recall_by_shape.py`, and add
      `specs/005-interprocedural-depth/` to the design-record list. Depends on: T041.
- [X] T048 [P] Update `docs/PURPOSE.md`'s Roadmap: depth-of-difficulty moves from an unlisted gap to
      delivered-for-Python, with rolling depth out to the remaining five languages as the new deferred
      follow-up. Keep `codeFlows` partial-credit scoring listed as deferred, and record what it would
      buy — separating flow analysis from sink-flagging by recall as well as precision, which this
      feature deliberately cannot do. Depends on: T041.
- [X] T049 Run quickstart.md end-to-end (all 10 steps) as final validation, including step 10's SC-008
      guard rail (Python at 80 sample files, +48%). Depends on: T042-T048.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: no dependencies; precedes everything.
- **Foundational (Phase 2)**: depends on Setup — BLOCKS all user stories.
- **User Stories (Phase 3-5)**: depend on Foundational, **and on each other in strict order**
  (US1 → US2 → US3).
- **Polish (Phase 6)**: depends on all three user stories.

### Within Each Phase

- Every code change is preceded by its failing test (T002→T003, T005→T006) — red before green.
- The two Phase 2 workstreams (generator collection, recall tool) are independent of each other and
  can proceed in parallel; only T008 (taxonomy) is independent of both.
- Sample-authoring tasks within a story are independent (different files) and fully parallelizable.
- Each story's regenerate → fixture → validate sequence is strictly sequential.

### Parallel Opportunities

- T002/T003/T004 (generator) and T005/T006/T007 (recall tool) are two independent chains; T008 is a
  third. All three can run concurrently.
- All 9 authoring tasks in Phase 3 (T009-T017) run in parallel.
- All 4 in Phase 4 (T021-T024) run in parallel, after T020.
- All 9 in Phase 5 (T028-T036) run in parallel, after T027.
- T045-T048 (Polish docs) run in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Phase 1: pin the baseline.
2. Phase 2: generator learns the shapes, recall tool exists, taxonomy records eligibility.
3. Phase 3: inter-procedural samples.
4. **STOP and VALIDATE**: quickstart steps 2, 3, 5, 8.
5. Already usable: the corpus can now distinguish a taint engine from a grep, which it could not do
   at all before.

### Incremental Delivery

1. Setup + Foundational → tooling ready, all six corpora provably unaffected.
2. US1 → inter-procedural depth → MVP.
3. US2 → cross-file depth, after US1's checkpoint.
4. US3 → Path-Sanitized Negatives, after US2's checkpoint.
5. Polish, including publishing the design's measured limit.

---

## Notes

- **Never modify `tools/evaluate_scanner.py`,** and **never modify the variant-count check.** Both
  are standing rules above; each marks a design decision that was made deliberately and tested.
- Depth applies **only** to flow-bearing classes. Do not add an inter-procedural variant to CWE-798
  or CWE-306 to "finish the set" — there is no source-to-sink path to lengthen, and the sample would
  add reading burden without signal (research.md §5). T041 audits for exactly this.
- A Path-Sanitized Negative must keep its flow **and** keep the sanitizer out of the sink's function.
  Either violation silently hollows out US3's entire purpose; T040 asserts both.
- Read per-shape recall per class, not in aggregate. Semgrep (0.081) and Bandit (0.189) already miss
  most Python findings for reasons unrelated to depth, so an aggregate figure cannot attribute a
  change to analysis depth. Holding the class set fixed is what makes the comparison mean anything.
- Resist scope growth toward volume. SC-008's guard rail (+~50%) is a symptom check, not a budget: if
  the corpus grows much faster, the feature has drifted from discrimination toward bulk and
  contradicted its own premise.
- Commit after each authoring task or logical group.
