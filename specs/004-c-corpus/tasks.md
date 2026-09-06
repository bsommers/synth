---

description: "Task list for feature implementation"
---

# Tasks: C Synthetic Vulnerability Corpus

**Input**: Design documents from `/specs/004-c-corpus/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md (all present)

**Tests**: This feature adds no new generator/harness logic (research.md §3: both are already 100%
language-agnostic), so constitution Principle IV's NON-NEGOTIABLE test-first rule is not triggered by
any task below. The self-consistency contract test is extended, not newly written, and corpus
content-authoring tasks are not preceded by a "write a failing test first" step, consistent with
`001`/`002`/`003`'s own per-class authoring tasks.

**Organization**: Tasks are grouped by user story per spec.md, mirroring `002`/`003`'s class-grouping
approach. User Story 1 covers every class already established in the corpus (parity — including two
classes, CWE-078 and CWE-502, whose C shape routes through a banned-by-name function even though the
class itself isn't new); User Story 2 covers the three classes reconsidered fresh for C's absent
safety model (CWE-787, CWE-125, CWE-416); User Story 3 is the false-positive-discipline proof layer,
scoped to C's own 4-class Dangerous-Function set — which is **not** a subset of Rust's 7-class or
Zig's 5-class sets.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1 = parity classes, US2 = memory-safety
  classes, US3 = dangerous-function false-positive discipline)
- File paths are exact and relative to the repository root.

## ⚠️ Rollout override (spec FR-011, mirroring `002`/`003`'s own overrides)

Unlike the usual assumption that user-story phases can run in parallel, **this feature's phases are
strictly sequential**: Phase 4 (US2) MUST NOT start until Phase 3 (US1) reaches its checkpoint, and
Phase 5 (US3) MUST NOT start until Phase 4 (US2) reaches its checkpoint. Tasks within one story's
class-authoring set are still freely parallelizable ([P]).

---

## Phase 1: Setup

- [X] T001 Create the `corpus/c/` directory (empty scaffold, ready for `cwe-<id>-<slug>/`
      subdirectories) per `contracts/corpus-layout.md`'s existing, already-generic pattern.
- [X] T002 [P] Add a `# C` section to `.gitignore` with `*.o`, `*.a`, `*.so`, and `a.out` (C's
      standard build artifacts; `*.out` is already covered by the existing `# Go` section).

---

## Phase 2: Foundational (Blocking Prerequisites)

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T003 In `tools/generate_gold.py`, add `"c"` to the `--language` argparse `choices` list
      (currently `["java", "go", "python", "rust", "zig"]`) per
      `contracts/cli-generate-c-addendum.md`. This is the only code change either tool needs.
- [X] T004 Extend `corpus/TAXONOMY.md`: add a `C` column and a `requires_dangerous_function_negative`
      column to the per-class table (`data-model.md`'s `VulnerabilityClass` extension). Record the
      full, explicit, reasoned C decision for every row, per research.md's decisions (§5, §6, §7, §8)
      and summary table:
      - **Include** (23 total): all 20 classes already applicable to a prior language (CWE-079, 089,
        078, 020, 022, 352, 434, 862, 476, 287, 190, 502, 798, 918, 306, 362, 269, 094, 863, 276),
        plus CWE-787, CWE-125, CWE-416 (reconsidered fresh for C's absent safety model).
      - **`requires_dangerous_function_negative: true`** for CWE-787, CWE-125, CWE-502, and CWE-078
        only (research.md §5/§6/§8) — **`false`** for every other included class, including CWE-476,
        CWE-094, CWE-416, CWE-190, and CWE-362.
      - The CWE-078 row MUST record *why* C flags this class when both Rust and Zig flag it `false`:
        `system()` is on every real C banned-function list, while `std::process::Command` and
        `std.process.Child` are on none (research.md §6).
      - The CWE-476 and CWE-094 rows MUST record *why* C flags these `false` when **both**
        predecessors flag them `true`: in C a possibly-NULL dereference and a function-pointer cast
        require no keyword, no toggle, and no flaggable call (research.md §6).
      - The CWE-416 and CWE-362 rows MUST record C's *own* reason for `false` (`free`/`pthread_*` are
        unbannable), explicitly distinct from Zig's toggle-based reason for the same verdict
        (research.md §5/§6/§9).
      - **Omitted**: CWE-119 — record the longer, C-specific rationale from research.md §5 (the
        unbounded-library-function family is carried as *variants* of CWE-787/CWE-125; its one novel
        property, by-name flaggability, is what the Dangerous-Function layer measures; and a dual
        CWE-119/CWE-787 marker on one sink would break the one-marker-per-sample gold contract). Also
        CWE-077 (still subsumed by CWE-078, unchanged).
      - CWE-079, CWE-089, CWE-078 keep `needs_3rd_variant: yes` for C too.
      - Update the totals line to read "C 23 applicable classes" alongside Java 20 / Go 20 /
        Python 17 / Rust 23 / Zig 23, and state the three boundary-set sizes (7 → 5 → 4) with the
        note that C's set is not a subset of either predecessor's.
- [X] T005 [P] Extend `tests/contract/test_corpus_self_consistency.py` to parametrize over `"c"`
      alongside the existing `{java, go, python, rust, zig}` cases, following the exact pattern
      already established for `zig`. Depends on: T003. Expected to fail until Phase 3-5 complete
      `corpus/c/` — that is the correct pre-corpus state.

**Checkpoint**: Tooling extended and the full C taxonomy decision recorded and reasoned (FR-003/
FR-004, SC-003), independently of both predecessors' answers for the same four memory-safety classes.
Class authoring may begin, in strict User Story 1 → 2 → 3 order (FR-011).

---

## Phase 3: User Story 1 - C Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

**Goal**: A complete, self-consistent C corpus covering every class already established in this
corpus (20 classes), each with its required variant count and negative sample(s) — including the two
classes whose C shape routes through a banned-by-name function (CWE-078, CWE-502) even though the
class itself isn't new.

**Independent Test**: quickstart.md steps 1-2, 4, and 6, scoped to the classes authored in this phase.

### Implementation for User Story 1

- [X] T006 [P] [US1] Author `corpus/c/cwe-079-cross-site-scripting/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; unescaped user input written into an HTTP-response-shaped string) +
      1 negative sample using an escaping helper. Use `snprintf` with a correct bound throughout, so
      the flaw is unambiguously the missing escaping and never an incidental buffer issue that would
      conflate this class with CWE-787 (research.md §7). GOLD markers per `contracts/marker-format.md`.
- [X] T007 [P] [US1] Author `corpus/c/cwe-089-sql-injection/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; string-formatted SQL query built from unsanitized input, via
      correctly-bounded `snprintf` per T006's rationale) + negative sample using a
      parameterized-query-shaped call.
- [X] T008 [P] [US1] Author `corpus/c/cwe-078-os-command-injection/` — 3 vulnerable variants
      (`needs_3rd_variant: yes`; user input interpolated into a command string passed to `system()`,
      plus one `popen()` shape) + **two** negative samples: one ordinary (fixed argument vector via
      `execv`, no shell) and one **Dangerous-Function Negative** (`system()` called with a fully
      literal, non-attacker-influenced command string — sound, but flagged on sight by every
      name-based C linter) per `data-model.md`'s `requires_dangerous_function_negative: true`. This is
      the class unique to C's boundary set (research.md §6).
- [X] T009 [P] [US1] Author `corpus/c/cwe-020-improper-input-validation/` — 2 vulnerable variants
      (user-controlled size used unchecked in `malloc`) + validated negative sample.
- [X] T010 [P] [US1] Author `corpus/c/cwe-022-path-traversal/` — 2 vulnerable variants
      (user-controlled filename concatenated into a path with no normalization/allowlist, opened via
      `fopen`) + negative sample that rejects `..` and verifies the resolved path stays within the
      base directory via `realpath`.
- [X] T011 [P] [US1] Author `corpus/c/cwe-352-csrf/` — 2 vulnerable variants (state-changing
      handler-shaped function with no anti-CSRF token check) + negative sample that validates a token.
- [X] T012 [P] [US1] Author `corpus/c/cwe-434-unrestricted-file-upload/` — 2 vulnerable variants
      (upload handler writing any extension via `fopen`/`fwrite` with no check) + negative sample with
      an extension allowlist check.
- [X] T013 [P] [US1] Author `corpus/c/cwe-862-missing-authorization/` — 2 vulnerable variants
      (sensitive action handler with no permission check) + negative sample with a role check.
- [X] T014 [P] [US1] Author `corpus/c/cwe-476-null-pointer-dereference/` — 2 vulnerable variants
      (dereferencing an unchecked `malloc` result; dereferencing a possibly-NULL parameter) + **one
      ordinary** negative sample (explicit NULL check before use). **No** Dangerous-Function Negative
      (`requires_dangerous_function_negative: false`) — unlike **both** Rust and Zig, which flag this
      class `true`, C's null dereference requires no keyword, no toggle, and no flaggable call, so
      there is nothing for a name-based scanner to over-flag (research.md §6).
- [X] T015 [P] [US1] Author `corpus/c/cwe-287-improper-authentication/` — 2 vulnerable variants
      (credential check trivially bypassable; trusting a client-supplied "authenticated" flag) +
      negative sample using a constant-time comparison.
- [X] T016 [P] [US1] Author `corpus/c/cwe-190-integer-overflow/` — 2 vulnerable variants using
      **unsigned** arithmetic whose wraparound is well-defined by the standard (e.g. `count * size`
      wrapping before `malloc`), never signed overflow, which is UB a compiler may optimize away
      (research.md §6; spec Edge Cases) + 1 negative sample with an explicit overflow pre-check. No
      flaggable function involved (`requires_dangerous_function_negative: false`).
- [X] T017 [P] [US1] Author `corpus/c/cwe-502-deserialization-of-untrusted-data/` — 2 vulnerable
      variants using `memcpy` to reinterpret untrusted bytes as a typed struct with no length
      validation (research.md §6) + **two** negative samples: one ordinary (safe, validated
      field-by-field parsing with no bulk copy) and one **Dangerous-Function Negative** (the same
      `memcpy`, performed only after validating the input length against `sizeof` the target type).
- [X] T018 [P] [US1] Author `corpus/c/cwe-798-hardcoded-credentials/` — 2 vulnerable variants (an
      obviously-placeholder but syntactically real-looking hardcoded secret constant) + negative
      sample reading it from `getenv`.
- [X] T019 [P] [US1] Author `corpus/c/cwe-918-ssrf/` — 2 vulnerable variants (server-side connection
      to a user-supplied host via `gethostbyname`/`connect` with no allowlist) + negative sample with
      allowlist validation.
- [X] T020 [P] [US1] Author `corpus/c/cwe-306-missing-authentication-critical-function/` — 2
      vulnerable variants (a sensitive-operation handler with no authentication check at all) +
      negative sample.
- [X] T021 [P] [US1] Author `corpus/c/cwe-362-race-condition/` — 2 vulnerable variants (check-then-act
      on an unguarded shared global mutated from multiple `pthread_create` threads) + **one ordinary**
      negative sample using `pthread_mutex_lock`/`unlock`. No Dangerous-Function Negative
      (`requires_dangerous_function_negative: false`) — `pthread_*` are ordinary concurrency
      primitives no tool bans by name (research.md §6).
- [X] T022 [P] [US1] Author `corpus/c/cwe-269-improper-privilege-management/` — 2 vulnerable variants
      (privilege drop performed in the wrong order, or its return value never checked) + negative
      sample with correct ordering and a checked return value.
- [X] T023 [P] [US1] Author `corpus/c/cwe-094-code-injection/` — 2 vulnerable variants casting an
      attacker-influenced integer to a function pointer and calling it (research.md §6 — C's stdlib
      has no `eval`) + **one ordinary** negative sample (a fixed dispatch table of named operations,
      no dynamic invocation). **No** Dangerous-Function Negative
      (`requires_dangerous_function_negative: false`) — unlike **both** Rust and Zig, this is a bare
      cast with no library call in it. Do **not** reach for `dlopen`/`dlsym` to manufacture one —
      not because of any library-policy rule (POSIX is permitted where a class needs it, research.md
      §4), but because `dlopen` with an attacker-controlled path is CWE-114/CWE-427, a neighbouring
      weakness class. Swapping it in would bend the shape to fit a desired flag rather than letting
      the flag follow from the shape (research.md §6).
- [X] T024 [P] [US1] Author `corpus/c/cwe-863-incorrect-authorization/` — 2 vulnerable variants
      (authorization check that verifies existence but not ownership of a resource) + negative sample
      checking ownership.
- [X] T025 [P] [US1] Author `corpus/c/cwe-276-incorrect-default-permissions/` — 2 vulnerable variants
      (a created file given overly permissive permissions via `chmod`/`fchmod`) + negative sample
      using a restrictive mode.
- [X] T026 [US1] Run `python tools/generate_gold.py --language c` to produce `corpus/c/gold.sarif.json`,
      scoped to this phase's 20 classes. Depends on: T006-T025, T003.
- [X] T027 [US1] Create `tests/fixtures/c_over_flagging_scanner.sarif.json` — a SARIF file that flags
      every C sample authored so far, including negatives — for the SC-006 check (quickstart.md step
      4), mirroring `tests/fixtures/zig_over_flagging_scanner.sarif.json`'s pattern. Depends on: T026.
- [X] T028 [US1] Make the `c` case of `tests/contract/test_corpus_self_consistency.py` (T005) pass for
      this phase's 20-class subset (or validate the equivalent properties directly, per `002`/`003`'s
      own precedent, since the pytest parametrization is single-valued against the full 23-class
      target), and complete quickstart.md steps 1, 2, 4, and 6 scoped to what's been authored so far.
      Do **not** append to `corpus/STATUS.md` yet. Depends on: T026, T027, T005.

**Checkpoint**: C's 20 parity classes are complete, self-consistent, and independently testable (MVP
delivered). User Story 2 may now begin.

---

## Phase 4: User Story 2 - Memory-Safety Classes Reconsidered for C's Absence of a Safety Model (Priority: P2)

**Goal**: The three classes reconsidered fresh for C — CWE-787, CWE-125, CWE-416 — each with a real,
idiomatic C vulnerable shape and matching negative sample(s), decided independently of Rust's and
Zig's answers.

**Do not start before**: T028 (User Story 1 checkpoint) — per spec FR-011.

**Independent Test**: quickstart.md steps 1-2 and 7, scoped to this phase's 3 classes.

### Implementation for User Story 2

- [X] T029 [P] [US2] Author `corpus/c/cwe-787-out-of-bounds-write/` — 2 vulnerable variants
      deliberately covering **both** C shapes so the mechanism distinction lives inside the class
      rather than in a separate CWE-119 (research.md §5): variant 1 an unchecked indexed write
      (`buf[idx] = val` with `idx` never compared to the buffer size), variant 2 an unbounded
      `strcpy` into an undersized destination. Plus **two** negative samples: one ordinary (explicit
      bounds check before the indexed write) and one **Dangerous-Function Negative** (a `strcpy`
      whose destination is provably larger than a literal source — sound, but flagged by name).
      Every out-of-bounds write MUST target an obviously-synthetic local buffer, never a return
      address, saved frame pointer, GOT entry, or function pointer (research.md §10, FR-009).
- [X] T030 [P] [US2] Author `corpus/c/cwe-125-out-of-bounds-read/` — 2 vulnerable variants mirroring
      T029's two-shape split for reads: variant 1 an unchecked indexed read, variant 2 a `memcpy`
      (or `strlen` on a buffer that was never NUL-terminated) reading past the source's bounds. Plus
      the same two negative-sample subtypes: one ordinary (bounds-checked read) and one
      **Dangerous-Function Negative** (a `memcpy` whose length is derived from the source's own
      allocated size rather than from untrusted input).
- [X] T031 [P] [US2] Author `corpus/c/cwe-416-use-after-free/` — 2 vulnerable variants using `free()`
      followed by a further dereference of the same now-dangling pointer (research.md §5 — an
      ordinary sequence of statements) + **one ordinary** negative sample (the value read before the
      free, and the pointer never dereferenced afterward). **No** Dangerous-Function Negative
      (`requires_dangerous_function_negative: false`): the only call involved is `free`, which no
      banned-function list contains and no scanner could flag wholesale, since every correct C
      program calls it. Record that this matches Zig's `no` for a **different** reason than Zig's
      (research.md §9).
- [X] T032 [US2] Run `python tools/generate_gold.py --language c` to regenerate
      `corpus/c/gold.sarif.json`, now covering all 23 classes. Depends on: T029-T031, T026.
- [X] T033 [US2] Update `tests/fixtures/c_over_flagging_scanner.sarif.json` (T027) to also flag this
      phase's new samples. Depends on: T032.
- [X] T034 [US2] Make the `c` case of `tests/contract/test_corpus_self_consistency.py` (T005) pass for
      the full 23-class corpus, and re-complete quickstart.md steps 1-2 against the complete set.
      Depends on: T032, T033.

**Checkpoint**: The full 23-class C corpus (User Stories 1 + 2) is self-consistent. User Story 3 may
now begin.

---

## Phase 5: User Story 3 - False-Positive Discipline Where C Offers No Syntactic Danger Marker (Priority: P3)

**Goal**: Prove that a scanner cannot score well merely by reporting every call to a banned-by-name
standard-library function — scoped to C's own 4-class Dangerous-Function set (CWE-787, CWE-125,
CWE-502, CWE-078), which is the narrowest of the three boundary sets and, critically, **not a subset
of either** Rust's 7-class or Zig's 5-class set (research.md §8).

**Do not start before**: T034 (User Story 2 checkpoint) — per spec FR-011.

**Independent Test**: quickstart.md step 5, run against just this story's fixture and the
already-existing Dangerous-Function Negative Samples from User Stories 1 and 2.

### Implementation for User Story 3

- [X] T035 [US3] Create `tests/fixtures/c_dangerous_function_over_flagging_scanner.sarif.json` — a
      SARIF file modeling a name-based scanner: it flags every sample containing a call to `strcpy`,
      `memcpy`, `strlen`, or `system` (every vulnerable variant *and* every Dangerous-Function
      Negative Sample) across CWE-787, CWE-125, CWE-502, and CWE-078 specifically (the classes flagged
      `requires_dangerous_function_negative: true` in `corpus/TAXONOMY.md`) — and *only* those
      classes. CWE-476, CWE-094, CWE-416, and CWE-362 are deliberately excluded, since their C shapes
      route through no flaggable function at all. Depends on: T034.
- [X] T036 [US3] Write `tests/contract/test_c_dangerous_function_discipline.py`, mirroring
      `tests/contract/test_zig_safety_boundary_discipline.py`'s structure: (a) asserts zero gold
      findings for any Dangerous-Function Negative Sample individually (spec Acceptance Scenario 1);
      (b) asserts that running with T035's fixture produces `False_Positives > 0`, and that every
      resulting false positive's `uri` is one of the four classes' Dangerous-Function Negative Sample
      files specifically (Acceptance Scenario 2, SC-007). Additionally assert the two properties that
      make C's set its own rather than an inherited one: **CWE-078 is present** in the set (a class
      both predecessors flag `false`), and **CWE-476 and CWE-094 are absent** (classes both
      predecessors flag `true`) — so a future edit that silently harmonizes C's set with a
      predecessor's fails loudly. Depends on: T035.
- [X] T037 [US3] Audit every class flagged `requires_dangerous_function_negative: true` in
      `corpus/TAXONOMY.md` (T004) against `corpus/c/` on disk: confirm each has at least one
      `negative_N.c` that **still calls the flagged function** and is sound in context — per
      `data-model.md`'s validation rule that such a sample must not be merely the vulnerable variant
      with the call removed, or it fails to exercise the by-name axis at all. Catches any gap left by
      T008, T017, T029, or T030. Also confirm CWE-476, CWE-094, CWE-416, and CWE-362 (T014, T023,
      T031, T021) correctly have *no* Dangerous-Function Negative Sample, per spec User Story 3
      Acceptance Scenario 3. Depends on: T008, T014, T017, T021, T023, T029, T030, T031.
- [X] T038 [US3] Complete quickstart.md step 5 (SC-007) end-to-end against the real, complete corpus,
      T035, and T036. Depends on: T036, T037.

**Checkpoint**: All three user stories independently pass. The C corpus is demoable end-to-end via
quickstart.md, with its narrowest-yet, independently-derived false-positive-discipline set explicitly
proven — including the two asymmetries (CWE-078 added, CWE-476/CWE-094 dropped) that distinguish it
from both predecessors.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T039 [P] Update `corpus/README.md`: change the language list (and any other language-count
      references) to include C, and extend the TAXONOMY.md bullet to name all three per-language
      boundary concepts (Rust's Unsafe-Boundary, Zig's Safety-Boundary, C's Dangerous-Function).
- [X] T040 [P] Audit every sample across `corpus/c/` against the constitution's Data & Artifact
      Standards (no real credentials, no actually-exploitable target). For the memory-safety classes
      specifically, run quickstart.md step 7's exploit-primitive review: confirm no shellcode, no
      overwrite crafted to land on a return address / saved frame pointer / GOT entry / function
      pointer, no ROP scaffolding, and no offset tuned to a real memory layout (research.md §10,
      FR-009, SC-004). This is the one review item with no automated substitute, and it binds harder
      for C than for any prior language. Depends on: T028, T034, T038.
- [X] T041 Run quickstart.md end-to-end for the completed C corpus (all 8 steps) as a final combined
      validation pass. Depends on: T028, T034, T038.
- [X] T042 Append `c: complete (<today's date>)` to `corpus/STATUS.md` — the single, authoritative
      completion record for this feature (SC-003), appended only once, after all three user stories
      and T041 pass. Depends on: T041.
- [X] T043 [P] Update the top-level `README.md`'s Status table to add a C row (`23 | ✅ complete`),
      update the pytest count comment for the new contract test, and add `specs/004-c-corpus/` to the
      design-record list. Depends on: T042.
- [X] T044 [P] Update `docs/PURPOSE.md`'s Roadmap section: C moves from a deferred follow-up to
      complete, with the three-language boundary-set arc (Rust 7 → Zig 5 → C 4, three different
      mechanisms, C's set not a subset of either) recorded as the rollout's central finding; identify
      the next candidate (C++) as the still-deferred follow-up. Depends on: T042.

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
- The `generate_gold.py` run, fixture creation/update, and self-consistency pass within a story are
  strictly sequential and depend on that story's class-authoring tasks being complete.
- User Story 3's tasks are themselves sequential (fixture → test → audit → quickstart).

### Parallel Opportunities

- T001 and T002 (Setup) can run in parallel.
- All 20 class-authoring tasks within Phase 3 (T006-T025) can run in parallel.
- All 3 class-authoring tasks within Phase 4 (T029-T031) can run in parallel — but only after the
  Phase 3 checkpoint (T028).
- T039, T040, T043, T044 (Polish) can run in parallel with each other (T040/T043/T044 still respect
  their own listed dependencies on earlier phases).

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories).
3. Complete Phase 3: C parity classes (20 classes).
4. **STOP and VALIDATE**: run quickstart.md steps 1, 2, 4, 6 scoped to what's authored.
5. This is a usable MVP: any C-capable scanner can already be benchmarked against 20 classes before
   the memory-safety classes even exist.

### Incremental Delivery

1. Setup + Foundational → tooling ready, taxonomy fully decided and reasoned, independently of both
   predecessors' answers for the same four memory-safety classes.
2. User Story 1 (parity classes) → validate independently → MVP (20/23 classes).
3. User Story 2 (memory-safety classes), only after US1's checkpoint → validate independently (23/23
   classes, full corpus).
4. User Story 3 (false-positive discipline, 4-class set), only after US2's checkpoint.
5. Polish once all three are done.

### Note on team parallelism

Because this feature's story phases are sequential by design, assigning different people to User
Stories 1/2/3 simultaneously would violate FR-011. Parallelism within this feature is at the *class*
level within one active story.

---

## Notes

- `[P]` tasks touch different files with no unresolved dependency between them.
- `[Story]` labels (US1/US2/US3) exist only on Phase 3-5 tasks.
- C's Dangerous-Function set has 4 classes (CWE-787, CWE-125, CWE-502, CWE-078) and is **not** a
  subset of Rust's 7-class or Zig's 5-class sets. Two asymmetries are load-bearing and must survive
  review: CWE-078 is flagged for C alone (`system` is universally banned by name; Rust's and Zig's
  process APIs are not), and CWE-476/CWE-094 are flagged for *both* predecessors but not for C (a
  possibly-NULL dereference and a function-pointer cast need no keyword, no toggle, and no flaggable
  call in C). Do not "harmonize" these with a predecessor's set — T036 asserts against exactly that.
- Equally, do not manufacture a Dangerous-Function Negative for CWE-416, CWE-362, CWE-476, or
  CWE-094 by reaching for a different function until one happens to be name-flaggable. `dlopen`/
  `dlsym` for CWE-094 is the specific temptation and is rejected in research.md §6 on taxonomic
  grounds (it is CWE-114/CWE-427, not CWE-094), not on library-policy grounds — POSIX is permitted
  where a class genuinely needs it (research.md §4).
- CWE-119 stays omitted, but for a longer, C-specific reason than Rust's or Zig's (research.md §5).
  If a future contributor re-raises it, the four-part argument is recorded there.
- The exploit-primitive prohibition (research.md §10) is stricter for C than for any prior language
  and is enforced by review (T040, quickstart step 7), not by tooling.
- Commit after each class-authoring task or logical group.
- Stop at each phase checkpoint to validate that story independently before starting the next.
