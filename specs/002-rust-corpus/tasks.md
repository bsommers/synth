---

description: "Task list for feature implementation"
---

# Tasks: Rust Synthetic Vulnerability Corpus

**Input**: Design documents from `/specs/002-rust-corpus/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md (all present)

**Tests**: This feature adds no new generator/harness logic (`research.md` #3: both are already
100% language-agnostic), so constitution Principle IV's NON-NEGOTIABLE test-first rule — which
governs changes to TP/FP/FN classification/matching/metric code — is not triggered by any task
below. The self-consistency contract test (T005) is extended, not newly written, and corpus
content-authoring tasks are not preceded by a "write a failing test first" step, consistent with
how `001`'s own per-class authoring tasks (T010-T029, etc.) worked.

**Organization**: Tasks are grouped by user story per spec.md. Unlike `001` (which split by
language), this feature is a single language split by class-grouping: User Story 1 covers every
class already established for Java/Go/Python (parity, including five classes whose Rust shape
uses `unsafe` even though the class itself isn't new); User Story 2 covers the three classes no
prior language could express at all (newly unlocked by `unsafe`); User Story 3 is the
false-positive-discipline proof layer over both, and can only be meaningfully tested once User
Story 1 and 2's classes — and their Unsafe-Boundary Negative Samples — already exist.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1 = parity classes, US2 = memory-safety
  classes, US3 = unsafe-boundary false-positive discipline)
- File paths are exact and relative to the repository root.

## ⚠️ Rollout override (spec FR-011, mirroring the constitution's language-rollout discipline)

Unlike the usual assumption that user-story phases can run in parallel, **this feature's phases
are strictly sequential**: Phase 4 (US2) MUST NOT start until Phase 3 (US1) reaches its
checkpoint, and Phase 5 (US3) MUST NOT start until Phase 4 (US2) reaches its checkpoint — User
Story 3 specifically needs Unsafe-Boundary Negative Samples from both prior stories to exist
before its own tests have anything to exercise. Tasks within one story's class-authoring set are
still freely parallelizable ([P]).

---

## Phase 1: Setup

- [X] T001 Create the `corpus/rust/` directory (empty scaffold, ready for `cwe-<id>-<slug>/`
      subdirectories) per `contracts/corpus-layout.md`'s existing, already-generic pattern.
- [X] T002 [P] Add a `# Rust` section to `.gitignore` with `*.rs.bk` (rustfmt backup files) — note
      that `target/` (Rust's own build-output directory name) is already covered by the existing
      `# Java` section's `target/` entry, so no duplicate entry is needed there.

---

## Phase 2: Foundational (Blocking Prerequisites)

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T003 In `tools/generate_gold.py`, add `"rust"` to the `--language` argparse `choices` list
      (currently `["java", "go", "python"]`) per
      `contracts/cli-generate-rust-addendum.md`. This is the only code change either tool needs —
      `generate_gold()`'s core logic and all of `evaluate_scanner.py` are already
      language-agnostic (research.md #3).
      Note: also fixed a latent bug this task's own TAXONOMY.md column addition (T004) would have
      silently triggered — `_load_needs_3rd_variant` read the `needs_3rd_variant` flag by a
      hardcoded column index (`parts[6]`), which the new `Rust`/`requires_unsafe_boundary_negative`
      columns would have shifted for every language, not just Rust. Rewrote it to locate the
      column by header name instead. Verified: `_load_needs_3rd_variant` still returns exactly
      `{CWE-078, CWE-079, CWE-089}` against the updated table, and all 26 pre-existing tests still
      pass.
- [X] T004 Extend `corpus/TAXONOMY.md`: add a `Rust` column and a `requires_unsafe_boundary_negative`
      column to the per-class table (`data-model.md`'s `VulnerabilityClass` extension). Record the
      full, explicit, reasoned Rust decision for every row, per research.md's decisions (§4, §6,
      §7, §8) and summary table:
      - **Include** (23 total): all 20 classes already applicable to Java/Go/Python (CWE-079,
        089, 078, 020, 022, 352, 434, 862, 476, 287, 190, 502, 798, 918, 306, 362, 269, 094, 863,
        276), plus CWE-787, CWE-125, CWE-416 (newly unlocked via `unsafe`, never applicable to any
        prior language).
      - **`requires_unsafe_boundary_negative: true`** for CWE-787, CWE-125, CWE-416, CWE-476,
        CWE-362, CWE-502, CWE-094 (research.md #4/#6/#7/#8) — `false` for every other included
        class, including CWE-190 (release-mode wraparound needs no `unsafe`).
      - **Omitted** (unchanged from every other language): CWE-119 (still subsumed by CWE-787/
        CWE-125 — research.md #4's explicit non-default reasoning) and CWE-077 (still subsumed by
        CWE-078).
      - CWE-079, CWE-089, CWE-078 keep `needs_3rd_variant: yes` for Rust too (same
        syntactic-form-generalization rationale already established for Java/Go/Python).
      - Update the totals line to read "Rust 23 applicable classes" alongside the existing Java
        20 / Go 20 / Python 17.
- [X] T005 [P] Extend `tests/contract/test_corpus_self_consistency.py` to parametrize over
      `"rust"` alongside the existing `{java, go, python}` cases: for `rust`, run
      `tools/generate_gold.py`, assert byte-identical output against the committed
      `corpus/rust/gold.sarif.json`, assert SARIF v2.1.0 structural validity, then assert
      `evaluate_scanner.py` reports `Precision == Recall == 1.0` with zero FP/FN when run with
      that file as both `--gold` and `--scanner`. Depends on: T003. Expected to fail until
      Phase 3-5 complete `corpus/rust/` — that is the correct pre-corpus state, mirroring `001`'s
      own T009.

**Checkpoint**: Tooling extended and the full Rust taxonomy decision recorded and reasoned
(FR-003/FR-004, SC-003). Class authoring may begin, in strict User Story 1 → 2 → 3 order (FR-011).

---

## Phase 3: User Story 1 - Rust Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

**Goal**: A complete, self-consistent Rust corpus covering every class already established for
Java, Go, and Python (20 classes), each with its required variant count and negative sample(s) —
including the five classes whose Rust shape happens to use `unsafe` (CWE-476, CWE-190, CWE-362,
CWE-502, CWE-094) even though the class itself isn't new to this corpus.

**Independent Test**: quickstart.md steps 1-2, 4, and 6, scoped to the classes authored in this
phase.

### Implementation for User Story 1

- [X] T006 [P] [US1] Author `corpus/rust/cwe-079-cross-site-scripting/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; unescaped user input written into an HTTP-response-shaped string)
      + 1 negative sample using an escaping/templating equivalent, GOLD markers per
      `contracts/marker-format.md`.
- [X] T007 [P] [US1] Author `corpus/rust/cwe-089-sql-injection/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; string-formatted SQL query built from unsanitized input) +
      negative sample using a parameterized-query-shaped call.
- [X] T008 [P] [US1] Author `corpus/rust/cwe-078-os-command-injection/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; user input passed unsanitized into
      `std::process::Command::new("sh").arg("-c")`) + negative sample using a fixed argument
      list.
- [X] T009 [P] [US1] Author `corpus/rust/cwe-020-improper-input-validation/` — 2 vulnerable
      variants (user-controlled size used unchecked as a `Vec`/allocation size, e.g.
      `vec![0u8; untrusted_size]`) + validated negative sample.
- [X] T010 [P] [US1] Author `corpus/rust/cwe-022-path-traversal/` — 2 vulnerable variants
      (user-controlled filename concatenated into a path passed to `std::fs::File::open` with no
      normalization/allowlist) + negative sample that canonicalizes and checks the path.
- [X] T011 [P] [US1] Author `corpus/rust/cwe-352-csrf/` — 2 vulnerable variants (state-changing
      handler-shaped function with no anti-CSRF token check) + negative sample that validates a
      token, following the same minimal-handler-function shape Go's own CSRF samples already use
      (research.md #2 — no third-party web framework).
- [X] T012 [P] [US1] Author `corpus/rust/cwe-434-unrestricted-file-upload/` — 2 vulnerable
      variants (upload handler accepting any extension via `std::fs::write` with no check) +
      negative sample with an allowlist check.
- [X] T013 [P] [US1] Author `corpus/rust/cwe-862-missing-authorization/` — 2 vulnerable variants
      (sensitive action handler with no permission check) + negative sample with a role check.
- [X] T014 [P] [US1] Author `corpus/rust/cwe-476-null-pointer-dereference/` — 2 vulnerable
      variants using `unsafe` to dereference a raw pointer that can be null (e.g.
      `unsafe { *ptr }` with no null check) + **two** negative samples: one ordinary (safe
      `Option<T>` handling, no `unsafe` at all) and one Unsafe-Boundary Negative
      (`unsafe { if !ptr.is_null() { *ptr } else { ... } }` — a null check immediately preceding
      the dereference) per `data-model.md`'s `requires_unsafe_boundary_negative: true`
      (research.md #6).
- [X] T015 [P] [US1] Author `corpus/rust/cwe-287-improper-authentication/` — 2 vulnerable variants
      (login check that can be bypassed, e.g. a short-circuiting or non-constant-time comparison)
      + negative sample using constant-time comparison.
- [X] T016 [P] [US1] Author `corpus/rust/cwe-190-integer-overflow/` — 2 vulnerable variants
      (user-controlled value multiplied into a fixed-width integer relying on release-mode's
      default silent wraparound, e.g. plain `+`/`*` with no `checked_`/`overflowing_` guard) + 1
      negative sample using `checked_add`/`checked_mul` (or an explicitly widened type). No
      `unsafe` involved (`requires_unsafe_boundary_negative: false` — research.md #6) — only one
      negative sample is needed.
- [X] T017 [P] [US1] Author `corpus/rust/cwe-502-deserialization-of-untrusted-data/` — 2
      vulnerable variants using `unsafe` to reinterpret untrusted bytes as a typed value with no
      validation (`std::mem::transmute` or `std::ptr::read` from an untrusted buffer, per
      research.md #7) + **two** negative samples: one ordinary (a safe, validated parsing
      approach, e.g. manual field-by-field parsing with bounds/range checks) and one
      Unsafe-Boundary Negative (the same `unsafe` reinterpretation, but only after validating the
      buffer's length/discriminant matches the target type).
- [X] T018 [P] [US1] Author `corpus/rust/cwe-798-hardcoded-credentials/` — 2 vulnerable variants
      (an obviously-placeholder but syntactically real-looking hardcoded secret constant used for
      auth) + negative sample reading it from an environment variable/external config.
- [X] T019 [P] [US1] Author `corpus/rust/cwe-918-ssrf/` — 2 vulnerable variants (server-side fetch
      of a user-supplied URL/host with no allowlist) + negative sample with allowlist validation.
- [X] T020 [P] [US1] Author `corpus/rust/cwe-306-missing-authentication-critical-function/` — 2
      vulnerable variants (a sensitive-operation handler with no authentication check at all) +
      negative sample.
- [X] T021 [P] [US1] Author `corpus/rust/cwe-362-race-condition/` — 2 vulnerable variants using
      `unsafe` shared mutable state across threads with no synchronization (e.g. a `static mut`
      counter incremented from multiple `std::thread::spawn` closures via `unsafe`) + **two**
      negative samples: one ordinary (`Arc<Mutex<_>>` or `AtomicUsize`, no `unsafe` at all) and
      one Unsafe-Boundary Negative (the same `static mut` pattern, but correctly guarded by a
      `Mutex`/atomic operation around every access).
- [X] T022 [P] [US1] Author `corpus/rust/cwe-269-improper-privilege-management/` — 2 vulnerable
      variants (privilege drop performed in the wrong order or not verified) + negative sample
      with correct ordering.
- [X] T023 [P] [US1] Author `corpus/rust/cwe-094-code-injection/` — 2 vulnerable variants using
      `unsafe` function-pointer transmutation to invoke attacker-influenced data as code (e.g.
      `unsafe { std::mem::transmute::<*const (), fn()>(untrusted_addr)() }`, per research.md #8 —
      not a dynamic-script `eval`, which Rust's stdlib has no equivalent of) + **two** negative
      samples: one ordinary (no dynamic invocation at all — a fixed, statically-known function
      call) and one Unsafe-Boundary Negative (the transmute only ever targets a value from a
      fixed, validated allow-list of known function pointers, never raw untrusted data).
- [X] T024 [P] [US1] Author `corpus/rust/cwe-863-incorrect-authorization/` — 2 vulnerable variants
      (authorization check that verifies existence but not ownership of a resource) + negative
      sample checking ownership.
- [X] T025 [P] [US1] Author `corpus/rust/cwe-276-incorrect-default-permissions/` — 2 vulnerable
      variants (a created file given overly permissive Unix permissions via
      `std::fs::Permissions`/`set_permissions`) + negative sample using a restrictive mode.
- [X] T026 [US1] Run `python tools/generate_gold.py --language rust` to produce
      `corpus/rust/gold.sarif.json`, scoped to this phase's 20 classes. Depends on: T006-T025,
      T003.
- [X] T027 [US1] Create `tests/fixtures/rust_over_flagging_scanner.sarif.json` — a SARIF file
      that flags every Rust sample authored so far, including negatives — for the SC-006 check
      (quickstart.md step 4), mirroring `tests/fixtures/java_over_flagging_scanner.sarif.json`'s
      existing pattern. Depends on: T026.
- [X] T028 [US1] Make the `rust` case of `tests/contract/test_corpus_self_consistency.py` (T005)
      pass for this phase's 20-class subset, and complete quickstart.md steps 1, 2, 4, and 6
      scoped to what's been authored so far. Do **not** append to `corpus/STATUS.md` yet — the
      completion record is a single line for the whole Rust corpus, appended only once User
      Stories 2 and 3 are also done (T042). Depends on: T026, T027, T005.
      Note: the pytest-parametrized `test_corpus_self_consistency[rust]` case itself is
      single-valued against the full `EXPECTED_CLASS_COUNTS["rust"] = 23` (unlike `001`, where
      java/go/python were three separate, independently-completable features) — it correctly
      still fails here (`found 20, expected 23`) until T034. Validated the actual
      self-consistency properties directly instead: `generate_gold.py --language rust` found 20
      classes/43 findings, reran byte-identical (`git diff` empty), `evaluate_scanner.py` against
      its own gold file reported Precision=Recall=1.0 with 0 FP/0 FN, and against T027's
      over-flagging fixture reported exactly 24 False_Positives (one per negative sample authored
      so far) with Recall still 1.0.

**Checkpoint**: Rust's 20 parity classes are complete, self-consistent, and independently
testable (MVP delivered). User Story 2 may now begin.

---

## Phase 4: User Story 2 - Memory-Safety Classes Newly Applicable via `unsafe` (Priority: P2)

**Goal**: The three classes no prior language in this corpus could express at all — CWE-787,
CWE-125, CWE-416 — each with a real, `unsafe`-scoped vulnerable shape and matching negative
sample(s).

**Do not start before**: T028 (User Story 1 checkpoint) — per spec FR-011.

**Independent Test**: quickstart.md steps 1-2, scoped to this phase's 3 classes, run independently
of whether User Story 1's classes exist (research.md #4's classes have no dependency on the
parity classes' content).

### Implementation for User Story 2

- [X] T029 [P] [US2] Author `corpus/rust/cwe-787-out-of-bounds-write/` — 2 vulnerable variants
      using `unsafe` to write past a slice/allocation's bounds via a raw pointer (e.g.
      `unsafe { *buf.as_mut_ptr().add(idx) = val }` with `idx` unchecked against `buf.len()`,
      per research.md #4 and the Rustonomicon's own canonical example) + **two** negative
      samples: one ordinary (safe indexing `buf[idx] = val`, which panics rather than corrupting
      memory) and one Unsafe-Boundary Negative (the same raw-pointer write, guarded by
      `if idx < buf.len()` immediately before the `unsafe` block).
- [X] T030 [P] [US2] Author `corpus/rust/cwe-125-out-of-bounds-read/` — 2 vulnerable variants
      mirroring T029's shape for a read (`unsafe { *buf.as_ptr().add(idx) }`) + the same two
      negative-sample subtypes (safe indexing; bounds-checked `unsafe` read).
- [X] T031 [P] [US2] Author `corpus/rust/cwe-416-use-after-free/` — 2 vulnerable variants using
      `Box::into_raw` followed by `unsafe { drop(Box::from_raw(raw)) }` followed by a further
      dereference of the same now-dangling raw pointer (research.md #4) + **one** Unsafe-Boundary
      Negative sample only (per `data-model.md`: safe Rust cannot express a use-after-free at
      all, so there is no meaningful *ordinary* negative distinct from "don't use raw pointers" —
      the negative sample instead shows the raw pointer correctly never reused after
      `Box::from_raw` converts it back).
- [X] T032 [US2] Run `python tools/generate_gold.py --language rust` to regenerate
      `corpus/rust/gold.sarif.json`, now covering all 23 classes (User Story 1 + 2). Depends on:
      T029-T031, T026.
- [X] T033 [US2] Update `tests/fixtures/rust_over_flagging_scanner.sarif.json` (T027) to also
      flag this phase's new samples, keeping the SC-006 fixture in sync with the full corpus.
      Depends on: T032.
- [X] T034 [US2] Make the `rust` case of `tests/contract/test_corpus_self_consistency.py` (T005)
      pass for the full 23-class corpus, and re-complete quickstart.md steps 1-2 against the
      complete set. Depends on: T032, T033.

**Checkpoint**: The full 23-class Rust corpus (User Stories 1 + 2) is self-consistent. User Story
3 may now begin — it needs both stories' Unsafe-Boundary Negative Samples to already exist.

---

## Phase 5: User Story 3 - False-Positive Discipline at the Safe/`unsafe` Boundary (Priority: P3)

**Goal**: Prove that a scanner cannot score well on the memory-safety-adjacent classes merely by
treating every `unsafe` block as a finding — the corpus's Unsafe-Boundary Negative Samples
(authored across T014, T017, T021, T023, T029-T031) must actually be exercised as a distinct
false-positive check, not merely present as inert files.

**Do not start before**: T034 (User Story 2 checkpoint) — per spec FR-011 and this story's own
stated dependency on User Story 2's classes existing.

**Independent Test**: quickstart.md step 5, run against just this story's fixture and the
already-existing Unsafe-Boundary Negative Samples from User Stories 1 and 2.

### Implementation for User Story 3

- [X] T035 [US3] Create `tests/fixtures/rust_unsafe_over_flagging_scanner.sarif.json` — a SARIF
      file that flags every sample containing an `unsafe` block (every vulnerable variant *and*
      every Unsafe-Boundary Negative Sample) across CWE-787, CWE-125, CWE-416, CWE-476, CWE-362,
      CWE-502, and CWE-094 specifically (the classes flagged `requires_unsafe_boundary_negative:
      true` in `corpus/TAXONOMY.md`, T004) — and *only* those classes, not the rest of the
      corpus — simulating a scanner whose entire heuristic is "contains `unsafe`." Depends on:
      T034.
- [X] T036 [US3] Write `tests/contract/test_rust_unsafe_boundary_discipline.py`: (a) asserts that
      running `evaluate_scanner.py` with the corpus's own `gold.sarif.json` as `--gold` finds zero
      matching gold findings for any Unsafe-Boundary Negative Sample individually (spec User
      Story 3 Acceptance Scenario 1); (b) asserts that running with T035's fixture as `--scanner`
      against the same gold file produces `False_Positives > 0`, and that every resulting false
      positive's `uri` is one of the seven classes' Unsafe-Boundary Negative Sample files
      specifically, not a class outside that set (Acceptance Scenario 2, SC-007). Depends on:
      T035.
- [X] T037 [US3] Audit every class flagged `requires_unsafe_boundary_negative: true` in
      `corpus/TAXONOMY.md` (T004) against `corpus/rust/` on disk: confirm each one has at least
      one `negative_N.rs` whose `unsafe` block is actually guarded by an explicit,
      immediately-preceding bounds/validity check (or, for CWE-416, never reuses a raw pointer
      after `Box::from_raw`), per `docs/CORPUS.md` review guidance (`data-model.md`'s
      `negative_subtype: unsafe_boundary`) — catches any gap left by T014, T017, T021, T023, or
      T029-T031. Depends on: T014, T017, T021, T023, T029, T030, T031.
- [X] T038 [US3] Complete quickstart.md step 5 (SC-007) end-to-end against the real, complete
      corpus, T035, and T036. Depends on: T036, T037.

**Checkpoint**: All three user stories independently pass. The Rust corpus is demoable end-to-end
via quickstart.md, with false-positive discipline at the `unsafe` boundary explicitly proven, not
merely asserted.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T039 [P] Update `corpus/README.md`: change "Java, Go, and Python" (and any other
      language-count references) to include Rust, matching the pattern already used for the
      other three languages.
- [X] T040 [P] Audit every sample across `corpus/rust/` against the constitution's Data &
      Artifact Standards (no real credentials, no actually-exploitable network-reachable target)
      — SC-004. For the memory-safety classes (CWE-787, CWE-125, CWE-416) specifically, confirm
      samples demonstrate the vulnerable *shape* without needing to compile/execute (research.md
      #1 confirms nothing in this repository's own tooling ever compiles or runs them). Depends
      on: T028, T034, T038.
- [X] T041 Run quickstart.md end-to-end for the completed Rust corpus (all 7 steps) as a final
      combined validation pass. Depends on: T028, T034, T038.
- [X] T042 Append `rust: complete (<today's date>)` to `corpus/STATUS.md` — the single,
      authoritative completion record for this feature (SC-003; `data-model.md`'s
      `LanguageCorpus.is_complete`), appended only once, after all three user stories and T041
      pass. Depends on: T041.
- [X] T043 [P] Update the top-level `README.md`'s Status table to add a Rust row (`23 | ✅
      complete`, matching the existing Java/Go/Python rows' format) and update the "26 tests"
      quick-start comment if `test_corpus_self_consistency.py`'s Rust parametrization changes the
      total pytest count. Depends on: T042.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately.
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories.
- **User Stories (Phase 3-5)**: Depend on Foundational completion, **and on each other in strict
  order** (US1 → US2 → US3) per spec FR-011 — this feature does *not* follow the usual
  "stories can proceed in parallel" default, for the same reason `001`'s language rollout didn't.
- **Polish (Phase 6)**: Depends on all three user-story phases being complete.

### Within Each User Story

- Class-authoring tasks within a story are independent of each other (different directories) and
  fully parallelizable.
- The `generate_gold.py` run, fixture creation/update, and self-consistency pass within a story
  are strictly sequential and depend on that story's class-authoring tasks being complete.
- User Story 3's tasks are themselves sequential (fixture → test → audit → quickstart), since
  each depends on the previous one's output.

### Parallel Opportunities

- T001 and T002 (Setup) can run in parallel.
- All 20 class-authoring tasks within Phase 3 (T006-T025) can run in parallel.
- All 3 class-authoring tasks within Phase 4 (T029-T031) can run in parallel — but only after
  the Phase 3 checkpoint (T028).
- T039, T040, T043 (Polish) can run in parallel with each other (T040/T043 still respect their
  own listed dependencies on earlier phases).

---

## Parallel Example: User Story 1 (Rust Parity Classes)

```bash
# Launch several class-authoring tasks for User Story 1 together (different directories):
Task: "Author corpus/rust/cwe-079-cross-site-scripting/ per contracts/marker-format.md"
Task: "Author corpus/rust/cwe-089-sql-injection/ per contracts/marker-format.md"
Task: "Author corpus/rust/cwe-078-os-command-injection/ per contracts/marker-format.md"
Task: "Author corpus/rust/cwe-022-path-traversal/ per contracts/marker-format.md"
```

## Parallel Example: User Story 2 (Memory-Safety Classes)

```bash
Task: "Author corpus/rust/cwe-787-out-of-bounds-write/ per research.md #4"
Task: "Author corpus/rust/cwe-125-out-of-bounds-read/ per research.md #4"
Task: "Author corpus/rust/cwe-416-use-after-free/ per research.md #4"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories).
3. Complete Phase 3: Rust parity classes (20 classes).
4. **STOP and VALIDATE**: run quickstart.md steps 1, 2, 4, 6 scoped to what's authored; confirm
   the self-consistency contract test passes for the `rust` subset.
5. This is a usable MVP: any Rust-capable scanner can already be benchmarked against 20 classes —
   more than Python's total (17) — before the memory-safety classes even exist.

### Incremental Delivery

1. Setup + Foundational → tooling ready, taxonomy fully decided and reasoned.
2. User Story 1 (parity classes) → validate independently → MVP (20/23 classes).
3. User Story 2 (memory-safety classes), only after US1's checkpoint → validate independently
   (23/23 classes, full corpus).
4. User Story 3 (false-positive discipline), only after US2's checkpoint → proves the corpus's
   `unsafe`-boundary claims are actually tested, not just asserted.
5. Polish once all three are done.

### Note on team parallelism

Because this feature's story phases are sequential by design (mirroring the constitution's
cross-language rollout discipline at the within-feature level), assigning different people to
User Stories 1/2/3 simultaneously would violate FR-011. Parallelism within this feature is at the
*class* level within one active story (many people can author different classes in Phase 3 at
once), not across stories.

---

## Notes

- [P] tasks = different files, no dependencies within the same phase.
- [Story] label maps each task to its user story for traceability.
- Unlike `001`, no task here writes new generator/harness logic — every class-authoring task
  produces only corpus content (source files + implicit gold markers), consistent with this
  feature's Constitution Check finding "no scoring-logic code changes at all."
- Commit after each class-authoring task or logical group.
- Stop at each phase checkpoint to validate that story independently before starting the next.
- A class flagged `requires_unsafe_boundary_negative: true` needs its Unsafe-Boundary Negative
  Sample authored in the *same* task as its vulnerable variants (T014, T017, T021, T023, T029-
  T031) — not deferred to User Story 3, which only tests and audits samples that already exist.
