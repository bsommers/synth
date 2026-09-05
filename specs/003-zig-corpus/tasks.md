---

description: "Task list for feature implementation"
---

# Tasks: Zig Synthetic Vulnerability Corpus

**Input**: Design documents from `/specs/003-zig-corpus/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md (all present)

**Tests**: This feature adds no new generator/harness logic (research.md #2: both are already
100% language-agnostic), so constitution Principle IV's NON-NEGOTIABLE test-first rule is not
triggered by any task below. The self-consistency contract test is extended, not newly written,
and corpus content-authoring tasks are not preceded by a "write a failing test first" step,
consistent with `001`/`002`'s own per-class authoring tasks.

**Organization**: Tasks are grouped by user story per spec.md, mirroring `002-rust-corpus`'s
class-grouping approach (this is a single language, not a language-per-story split): User Story 1
covers every class already established in the corpus (parity, including classes whose Zig shape
touches a safety-check toggle even though the class itself isn't new); User Story 2 covers the
three classes reconsidered fresh for Zig's own safety model (CWE-787, CWE-125, CWE-416); User
Story 3 is the false-positive-discipline proof layer, scoped to Zig's own (narrower) 5-class
Safety-Boundary set — not a copy of Rust's 7-class Unsafe-Boundary set.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1 = parity classes, US2 = memory-safety
  classes, US3 = safety-boundary false-positive discipline)
- File paths are exact and relative to the repository root.

## ⚠️ Rollout override (spec FR-011, mirroring `002-rust-corpus`'s own override)

Unlike the usual assumption that user-story phases can run in parallel, **this feature's phases
are strictly sequential**: Phase 4 (US2) MUST NOT start until Phase 3 (US1) reaches its
checkpoint, and Phase 5 (US3) MUST NOT start until Phase 4 (US2) reaches its checkpoint. Tasks
within one story's class-authoring set are still freely parallelizable ([P]).

---

## Phase 1: Setup

- [X] T001 Create the `corpus/zig/` directory (empty scaffold, ready for `cwe-<id>-<slug>/`
      subdirectories) per `contracts/corpus-layout.md`'s existing, already-generic pattern.
- [X] T002 [P] Add a `# Zig` section to `.gitignore` with `.zig-cache/` and `zig-out/` (Zig's
      standard build-artifact directories).

---

## Phase 2: Foundational (Blocking Prerequisites)

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T003 In `tools/generate_gold.py`, add `"zig"` to the `--language` argparse `choices` list
      (currently `["java", "go", "python", "rust"]`) per
      `contracts/cli-generate-zig-addendum.md`. This is the only code change either tool needs.
- [X] T004 Extend `corpus/TAXONOMY.md`: add a `Zig` column and a `requires_safety_boundary_negative`
      column to the per-class table (`data-model.md`'s `VulnerabilityClass` extension). Record the
      full, explicit, reasoned Zig decision for every row, per research.md's decisions (§5, §6,
      §7, §8, §9) and summary table:
      - **Include** (23 total): all 20 classes already applicable to a prior language (CWE-079,
        089, 078, 020, 022, 352, 434, 862, 476, 287, 190, 502, 798, 918, 306, 362, 269, 094, 863,
        276), plus CWE-787, CWE-125, CWE-416 (reconsidered fresh for Zig's own safety model).
      - **`requires_safety_boundary_negative: true`** for CWE-787, CWE-125, CWE-476, CWE-502,
        CWE-094 only (research.md #5/#7/#8) — **`false`** for every other included class,
        including CWE-416, CWE-190, and CWE-362 (research.md #5/#6 — their Zig vulnerable shapes
        involve no safety-check toggle to over-flag, unlike Rust's analogous classes).
      - **Omitted** (unchanged): CWE-119 (still subsumed by CWE-787/CWE-125, independently
        re-derived for Zig — research.md #5) and CWE-077 (still subsumed by CWE-078).
      - CWE-079, CWE-089, CWE-078 keep `needs_3rd_variant: yes` for Zig too.
      - Update the totals line to read "Zig 23 applicable classes" alongside the existing Java 20
        / Go 20 / Python 17 / Rust 23.
- [X] T005 [P] Extend `tests/contract/test_corpus_self_consistency.py` to parametrize over `"zig"`
      alongside the existing `{java, go, python, rust}` cases, following the exact pattern already
      established for `rust`. Depends on: T003. Expected to fail until Phase 3-5 complete
      `corpus/zig/` — that is the correct pre-corpus state.

**Checkpoint**: Tooling extended and the full Zig taxonomy decision recorded and reasoned
(FR-003/FR-004, SC-003), independently of Rust's answers for the same four memory-safety classes.
Class authoring may begin, in strict User Story 1 → 2 → 3 order (FR-011).

---

## Phase 3: User Story 1 - Zig Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

**Goal**: A complete, self-consistent Zig corpus covering every class already established in this
corpus (20 classes), each with its required variant count and negative sample(s) — including the
five classes whose Zig shape happens to use a safety-check toggle (CWE-476, CWE-502, CWE-094) or a
build-mode-independent alternative (CWE-190), even though the class itself isn't new.

**Independent Test**: quickstart.md steps 1-2, 4, and 6, scoped to the classes authored in this
phase.

### Implementation for User Story 1

- [X] T006 [P] [US1] Author `corpus/zig/cwe-079-cross-site-scripting/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; unescaped user input written into an HTTP-response-shaped
      string) + 1 negative sample using an escaping equivalent, GOLD markers per
      `contracts/marker-format.md`.
- [X] T007 [P] [US1] Author `corpus/zig/cwe-089-sql-injection/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; string-formatted SQL query built from unsanitized input) +
      negative sample using a parameterized-query-shaped call.
- [X] T008 [P] [US1] Author `corpus/zig/cwe-078-os-command-injection/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; user input passed unsanitized into `std.process.Child` invoking
      a shell) + negative sample using a fixed argument list.
- [X] T009 [P] [US1] Author `corpus/zig/cwe-020-improper-input-validation/` — 2 vulnerable
      variants (user-controlled size used unchecked in `allocator.alloc`) + validated negative
      sample.
- [X] T010 [P] [US1] Author `corpus/zig/cwe-022-path-traversal/` — 2 vulnerable variants
      (user-controlled filename concatenated into a path with no normalization/allowlist,
      opened via `std.fs`) + negative sample that checks the resolved path stays within the base
      directory.
- [X] T011 [P] [US1] Author `corpus/zig/cwe-352-csrf/` — 2 vulnerable variants (state-changing
      handler-shaped function with no anti-CSRF token check) + negative sample that validates a
      token.
- [X] T012 [P] [US1] Author `corpus/zig/cwe-434-unrestricted-file-upload/` — 2 vulnerable
      variants (upload handler accepting any extension via `std.fs` with no check) + negative
      sample with an allowlist check.
- [X] T013 [P] [US1] Author `corpus/zig/cwe-862-missing-authorization/` — 2 vulnerable variants
      (sensitive action handler with no permission check) + negative sample with a role check.
- [X] T014 [P] [US1] Author `corpus/zig/cwe-476-null-pointer-dereference/` — 2 vulnerable
      variants using `@setRuntimeSafety(false)` around an optional `.?` unwrap on a value that
      can be `null` (research.md #6) + **two** negative samples: one ordinary (safe `orelse`/
      `if (value) |v|` handling, no safety toggle at all) and one Safety-Boundary Negative
      (the same disabled-safety unwrap, guarded by an explicit null check immediately before it)
      per `data-model.md`'s `requires_safety_boundary_negative: true`.
- [X] T015 [P] [US1] Author `corpus/zig/cwe-287-improper-authentication/` — 2 vulnerable variants
      (login check that can be bypassed) + negative sample using constant-time comparison.
- [X] T016 [P] [US1] Author `corpus/zig/cwe-190-integer-overflow/` — 2 vulnerable variants using
      wrapping arithmetic operators (`+%`/`*%`) that silently wrap regardless of build mode
      (research.md #6) + 1 negative sample using `std.math.add`/`std.math.mul` (returns an error
      on overflow instead of wrapping). No safety toggle involved
      (`requires_safety_boundary_negative: false`) — only one negative sample is needed.
- [X] T017 [P] [US1] Author `corpus/zig/cwe-502-deserialization-of-untrusted-data/` — 2
      vulnerable variants using `@ptrCast`/`@alignCast` to reinterpret untrusted bytes as a typed
      value with no length/alignment validation (research.md #7) + **two** negative samples: one
      ordinary (safe, validated field-by-field parsing) and one Safety-Boundary Negative (the
      same reinterpretation, but only after validating the buffer's length against the target
      type's size).
- [X] T018 [P] [US1] Author `corpus/zig/cwe-798-hardcoded-credentials/` — 2 vulnerable variants
      (an obviously-placeholder but syntactically real-looking hardcoded secret constant) +
      negative sample reading it from an environment variable.
- [X] T019 [P] [US1] Author `corpus/zig/cwe-918-ssrf/` — 2 vulnerable variants (server-side
      connection to a user-supplied host via `std.net.tcpConnectToHost` with no allowlist) +
      negative sample with allowlist validation.
- [X] T020 [P] [US1] Author `corpus/zig/cwe-306-missing-authentication-critical-function/` — 2
      vulnerable variants (a sensitive-operation handler with no authentication check at all) +
      negative sample.
- [X] T021 [P] [US1] Author `corpus/zig/cwe-362-race-condition/` — 2 vulnerable variants using an
      ordinary shared `var` mutated from multiple `std.Thread.spawn` closures with no
      synchronization (research.md #6 — no safety toggle involved) + **one** ordinary negative
      sample using `std.Thread.Mutex` (`requires_safety_boundary_negative: false`).
- [X] T022 [P] [US1] Author `corpus/zig/cwe-269-improper-privilege-management/` — 2 vulnerable
      variants (privilege drop performed in the wrong order or not verified) + negative sample
      with correct ordering.
- [X] T023 [P] [US1] Author `corpus/zig/cwe-094-code-injection/` — 2 vulnerable variants using
      `@ptrFromInt` to reinterpret an attacker-influenced address as a function pointer and call
      it (research.md #8 — not `eval`, which Zig's stdlib has no equivalent of) + **two** negative
      samples: one ordinary (no dynamic invocation at all) and one Safety-Boundary Negative (the
      cast restricted to a fixed, validated allow-list of known function addresses).
- [X] T024 [P] [US1] Author `corpus/zig/cwe-863-incorrect-authorization/` — 2 vulnerable variants
      (authorization check that verifies existence but not ownership of a resource) + negative
      sample checking ownership.
- [X] T025 [P] [US1] Author `corpus/zig/cwe-276-incorrect-default-permissions/` — 2 vulnerable
      variants (a created file given overly permissive permissions via `std.posix.fchmod`) +
      negative sample using a restrictive mode.
- [X] T026 [US1] Run `python tools/generate_gold.py --language zig` to produce
      `corpus/zig/gold.sarif.json`, scoped to this phase's 20 classes. Depends on: T006-T025, T003.
- [X] T027 [US1] Create `tests/fixtures/zig_over_flagging_scanner.sarif.json` — a SARIF file that
      flags every Zig sample authored so far, including negatives — for the SC-006 check
      (quickstart.md step 4), mirroring `tests/fixtures/rust_over_flagging_scanner.sarif.json`'s
      pattern. Depends on: T026.
- [X] T028 [US1] Make the `zig` case of `tests/contract/test_corpus_self_consistency.py` (T005)
      pass for this phase's 20-class subset (or validate the equivalent properties directly, per
      `002`'s own T028 precedent, since the pytest parametrization is single-valued against the
      full 23-class target), and complete quickstart.md steps 1, 2, 4, and 6 scoped to what's been
      authored so far. Do **not** append to `corpus/STATUS.md` yet. Depends on: T026, T027, T005.

**Checkpoint**: Zig's 20 parity classes are complete, self-consistent, and independently testable
(MVP delivered). User Story 2 may now begin.

---

## Phase 4: User Story 2 - Memory-Safety Classes Reconsidered for Zig's Own Safety Model (Priority: P2)

**Goal**: The three classes reconsidered fresh for Zig — CWE-787, CWE-125, CWE-416 — each with a
real, idiomatic Zig vulnerable shape and matching negative sample(s), decided independently of
Rust's own answers.

**Do not start before**: T028 (User Story 1 checkpoint) — per spec FR-011.

**Independent Test**: quickstart.md steps 1-2, scoped to this phase's 3 classes.

### Implementation for User Story 2

- [X] T029 [P] [US2] Author `corpus/zig/cwe-787-out-of-bounds-write/` — 2 vulnerable variants
      using `@setRuntimeSafety(false)` around a slice/pointer write past bounds (research.md #5)
      + **two** negative samples: one ordinary (safe indexing, which panics on OOB instead of
      corrupting memory) and one Safety-Boundary Negative (the same disabled-safety write,
      guarded by an explicit bounds check immediately before it).
- [X] T030 [P] [US2] Author `corpus/zig/cwe-125-out-of-bounds-read/` — 2 vulnerable variants
      mirroring T029's shape for a read + the same two negative-sample subtypes.
- [X] T031 [P] [US2] Author `corpus/zig/cwe-416-use-after-free/` — 2 vulnerable variants using
      `allocator.destroy`/`allocator.free` followed by a further dereference of the same
      now-dangling pointer (research.md #5 — an ordinary sequence of statements, no safety
      toggle involved) + **one ordinary** negative sample (a value simply never freed while still
      in use) — **no** Safety-Boundary Negative Sample needed
      (`requires_safety_boundary_negative: false`), unlike Rust's analogous class, since there is
      no distinguishing syntactic marker here for a scanner to over-flag.
- [X] T032 [US2] Run `python tools/generate_gold.py --language zig` to regenerate
      `corpus/zig/gold.sarif.json`, now covering all 23 classes. Depends on: T029-T031, T026.
- [X] T033 [US2] Update `tests/fixtures/zig_over_flagging_scanner.sarif.json` (T027) to also flag
      this phase's new samples. Depends on: T032.
- [X] T034 [US2] Make the `zig` case of `tests/contract/test_corpus_self_consistency.py` (T005)
      pass for the full 23-class corpus, and re-complete quickstart.md steps 1-2 against the
      complete set. Depends on: T032, T033.

**Checkpoint**: The full 23-class Zig corpus (User Stories 1 + 2) is self-consistent. User Story 3
may now begin.

---

## Phase 5: User Story 3 - False-Positive Discipline at Zig's Runtime-Safety Boundary (Priority: P3)

**Goal**: Prove that a scanner cannot score well on the safety-toggle-gated classes merely by
treating every occurrence of that toggle as a finding — scoped to Zig's own 5-class Safety-Boundary
set (CWE-787, CWE-125, CWE-476, CWE-502, CWE-094), which is narrower than Rust's 7-class
Unsafe-Boundary set by design (research.md #5/#6).

**Do not start before**: T034 (User Story 2 checkpoint) — per spec FR-011.

**Independent Test**: quickstart.md step 5, run against just this story's fixture and the
already-existing Safety-Boundary Negative Samples from User Stories 1 and 2.

### Implementation for User Story 3

- [X] T035 [US3] Create `tests/fixtures/zig_safety_over_flagging_scanner.sarif.json` — a SARIF
      file that flags every sample containing `@setRuntimeSafety(false)`, `@ptrCast`, or
      `@ptrFromInt` (every vulnerable variant *and* every Safety-Boundary Negative Sample) across
      CWE-787, CWE-125, CWE-476, CWE-502, and CWE-094 specifically (the classes flagged
      `requires_safety_boundary_negative: true` in `corpus/TAXONOMY.md`) — and *only* those
      classes; CWE-416 and CWE-362 are deliberately excluded from this fixture since their
      vulnerable shapes involve no such construct to over-flag. Depends on: T034.
- [X] T036 [US3] Write `tests/contract/test_zig_safety_boundary_discipline.py`, mirroring
      `tests/contract/test_rust_unsafe_boundary_discipline.py`'s structure: (a) asserts zero gold
      findings for any Safety-Boundary Negative Sample individually (spec Acceptance Scenario 1);
      (b) asserts that running with T035's fixture produces `False_Positives > 0`, and that every
      resulting false positive's `uri` is one of the five classes' Safety-Boundary Negative Sample
      files specifically (Acceptance Scenario 2, SC-007). Depends on: T035.
- [X] T037 [US3] Audit every class flagged `requires_safety_boundary_negative: true` in
      `corpus/TAXONOMY.md` (T004) against `corpus/zig/` on disk: confirm each has at least one
      `negative_N.zig` whose safety-disabling construct is actually guarded by an explicit,
      immediately-preceding validity check, per `docs/CORPUS.md` review guidance — catches any
      gap left by T014, T017, T023, or T029-T030. Also confirm CWE-416 and CWE-362 (T031, T021)
      correctly have *no* Safety-Boundary Negative Sample, per spec User Story 3 Acceptance
      Scenario 3. Depends on: T014, T017, T021, T023, T029, T030, T031.
- [X] T038 [US3] Complete quickstart.md step 5 (SC-007) end-to-end against the real, complete
      corpus, T035, and T036. Depends on: T036, T037.

**Checkpoint**: All three user stories independently pass. The Zig corpus is demoable end-to-end
via quickstart.md, with its narrower, independently-derived false-positive-discipline set
explicitly proven, not copied from Rust's.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T039 [P] Update `corpus/README.md`: change the language list (and any other language-count
      references) to include Zig.
- [X] T040 [P] Audit every sample across `corpus/zig/` against the constitution's Data & Artifact
      Standards (no real credentials, no actually-exploitable target). For the memory-safety
      classes specifically, confirm samples demonstrate the vulnerable *shape* without needing to
      compile/execute, and without depending on an unrecorded build-mode flag (spec Edge Cases).
      Depends on: T028, T034, T038.
- [X] T041 Run quickstart.md end-to-end for the completed Zig corpus (all 7 steps) as a final
      combined validation pass. Depends on: T028, T034, T038.
- [X] T042 Append `zig: complete (<today's date>)` to `corpus/STATUS.md` — the single,
      authoritative completion record for this feature (SC-003), appended only once, after all
      three user stories and T041 pass. Depends on: T041.
- [X] T043 [P] Update the top-level `README.md`'s Status table to add a Zig row (`23 | ✅
      complete`) and update the pytest count comment if the new contract test changes the total.
      Depends on: T042.
- [X] T044 [P] Update `docs/PURPOSE.md`'s Roadmap section: Zig moves from "next in the rollout" to
      complete; identify the next candidate (C, C++) as the still-deferred follow-up. Depends on:
      T042.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately.
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories.
- **User Stories (Phase 3-5)**: Depend on Foundational completion, **and on each other in strict
  order** (US1 → US2 → US3) per spec FR-011.
- **Polish (Phase 6)**: Depends on all three user-story phases being complete.

### Within Each User Story

- Class-authoring tasks within a story are independent of each other (different directories) and
  fully parallelizable.
- The `generate_gold.py` run, fixture creation/update, and self-consistency pass within a story
  are strictly sequential and depend on that story's class-authoring tasks being complete.
- User Story 3's tasks are themselves sequential (fixture → test → audit → quickstart).

### Parallel Opportunities

- T001 and T002 (Setup) can run in parallel.
- All 20 class-authoring tasks within Phase 3 (T006-T025) can run in parallel.
- All 3 class-authoring tasks within Phase 4 (T029-T031) can run in parallel — but only after the
  Phase 3 checkpoint (T028).
- T039, T040, T043, T044 (Polish) can run in parallel with each other (T040/T043/T044 still
  respect their own listed dependencies on earlier phases).

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories).
3. Complete Phase 3: Zig parity classes (20 classes).
4. **STOP and VALIDATE**: run quickstart.md steps 1, 2, 4, 6 scoped to what's authored.
5. This is a usable MVP: any Zig-capable scanner can already be benchmarked against 20 classes
   before the memory-safety classes even exist.

### Incremental Delivery

1. Setup + Foundational → tooling ready, taxonomy fully decided and reasoned, independently of
   Rust's own answers for the same four memory-safety classes.
2. User Story 1 (parity classes) → validate independently → MVP (20/23 classes).
3. User Story 2 (memory-safety classes), only after US1's checkpoint → validate independently
   (23/23 classes, full corpus).
4. User Story 3 (false-positive discipline, 5-class set), only after US2's checkpoint.
5. Polish once all three are done.

### Note on team parallelism

Because this feature's story phases are sequential by design, assigning different people to User
Stories 1/2/3 simultaneously would violate FR-011. Parallelism within this feature is at the
*class* level within one active story.

---

## Notes

- `[P]` tasks touch different files with no unresolved dependency between them.
- `[Story]` labels (US1/US2/US3) exist only on Phase 3-5 tasks.
- Unlike Rust's 7-class Unsafe-Boundary set, Zig's Safety-Boundary set has only 5 classes
  (CWE-787, CWE-125, CWE-476, CWE-502, CWE-094) — CWE-416 and CWE-362 are deliberately exempt
  (research.md #5/#6, FR-007's own exemption clause). Do not "complete the set" by inventing a
  Safety-Boundary Negative for these two classes; that would misrepresent Zig's actual mechanism.
- Commit after each class-authoring task or logical group.
- Stop at each phase checkpoint to validate that story independently before starting the next.
