---

description: "Task list for feature implementation"
---

# Tasks: Depth Samples for the Remaining Five Languages

**Input**: Design documents from `/specs/006-depth-all-languages/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md (all present)

**Tests**: No tooling changes at all — `generate_gold.py`, `evaluate_scanner.py`, and
`recall_by_shape.py` are untouched, so constitution Principle IV is not engaged. One existing
contract test is generalized from Python-only to six languages; corpus-authoring tasks are not
preceded by a failing test, consistent with every prior corpus feature.

**Organization**: Grouped by user story, then by language. US1 = the nine injection-style classes
every language shares with the Python pilot; US2 = the operator-sink classes the pilot never had
(CWE-787, CWE-125, CWE-190); US3 = cross-file groups, where the five languages genuinely differ.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: parallelizable (different files, no dependency)
- **[Story]**: US1 / US2 / US3
- Paths are exact and relative to the repository root.

## ⚠️ Four standing rules

1. **`tools/` is untouched.** If a task seems to need a generator or comparator change, a sample has
   been misnamed or mislaid out — the contract already covers every shape here.
2. **The sink must not reveal the value's origin** (research.md §1). String composition at the sink
   is forbidden; arithmetic and indexing are fine. This is `005`'s rule sharpened, not relaxed — its
   violation is what made `005`'s first cross-file samples measurably *easier* than single-function
   ones.
3. **Languages roll out strictly one at a time** (FR-011). After each language, verify the other five
   gold files are byte-identical before starting the next.
4. **Depth samples are never counted as vulnerable variants.** No class's variant requirement moves.

**Language order**: Go → Java → C → Rust → Zig. Go and Java first because real scanners (gosec,
Semgrep) exist for them, so SC-003 gets measured early rather than assumed. C third because its
cross-file boundary is the one carrying a genuine correctness trap.

---

## Phase 1: Foundational (Blocking Prerequisites)

- [X] T001 Generalize `005`'s sink check into `tests/contract/test_depth_sink_discipline.py`: for every
      depth sample in every language, assert the sink statement contains none of that language's
      string-composition constructs, per the table in
      `contracts/corpus-layout-multilang-depth-addendum.md` §3. Use a per-language token check, not a
      parser (research.md §5 — five grammars is disproportionate for a one-line property). Arithmetic
      and indexing MUST remain permitted, or CWE-190 and CWE-787 are excluded by accident. Must pass
      against the existing Python samples before any new language is authored.
- [X] T002 [P] Add two layout assertions to the same file: a C cross-file group's `.h` contains no
      function body (a body collapses the group into one translation unit and the boundary silently
      disappears), and a Go cross-file group's `.go` files all declare the same package (gosec and
      `go build` reject a directory whose files disagree — `docs/SCANNER_COMPARISON.md` records this
      having produced zero gosec results once already). Both vacuously pass until those samples exist.
- [X] T003 [P] Record per-language depth coverage as a note in `corpus/TAXONOMY.md` — which classes
      are eligible per language (`applicable ∩ is_flow_bearing`) and that eligibility is derived, not
      re-decided. **Change no column and no per-class value.**

**Checkpoint**: the discipline check is in place and green against Python before any new sample lands.

---

## Phase 2: User Story 1 — Injection-Style Classes, All Five Languages (Priority: P1) 🎯 MVP

**Goal**: the nine classes the pilot proved get inter-procedural samples and Path-Sanitized Negatives
in all five languages, making them measurable on analysis depth for the first time.

**Independent Test**: quickstart.md steps 1, 2 and 5, per language.

Each task authors, for one language, one `vuln_interproc_1.<ext>` and one
`negative_interproc_1.<ext>` per class. Vulnerable: the untrusted value crosses at least one function
boundary before an inert sink. Negative: the flow still crosses, but a sanitizer in a **different
function from the sink** neutralizes it.

Classes: CWE-079, 089, 078, 020, 022, 434, 502, 918, 094.

- [X] T004 [US1] `corpus/go/` — 9 classes × 2 files.
- [X] T005 [US1] Regenerate Go gold; verify the other five gold files are byte-identical; update Go's
      hash pin in `tests/contract/test_gold_files_unchanged.py`. Depends on: T004.
- [X] T006 [US1] `corpus/java/` — 9 classes × 2 files. Depends on: T005.
- [X] T007 [US1] Regenerate Java gold; verify isolation; update Java's hash pin. Depends on: T006.
- [X] T008 [US1] `corpus/c/` — 9 classes × 2 files. Depends on: T007.
- [X] T009 [US1] Regenerate C gold; verify isolation; update C's hash pin. Depends on: T008.
- [X] T010 [US1] `corpus/rust/` — 9 classes × 2 files. Depends on: T009.
- [X] T011 [US1] Regenerate Rust gold; verify isolation; update Rust's hash pin. Depends on: T010.
- [X] T012 [US1] `corpus/zig/` — 9 classes × 2 files. Depends on: T011.
- [X] T013 [US1] Regenerate Zig gold; verify isolation; update Zig's hash pin. Depends on: T012.

**Checkpoint**: all six languages have inter-procedural depth coverage for the shared classes (MVP).

---

## Phase 3: User Story 2 — Operator-Sink Classes (Priority: P2)

**Goal**: the classes the pilot never had — CWE-190 (all five) and CWE-787/CWE-125 (Rust, Zig, C) —
where the sink is a language operator rather than a library call, so no name-based scanner can find
it at any depth.

**Do not start before**: T013.

**Independent Test**: quickstart.md steps 2 and 5, scoped to these classes.

- [ ] T014 [P] [US2] CWE-190 inter-procedural + Path-Sanitized Negative for **Go** and **Java**. The
      untrusted operand arrives from another function; the overflowing arithmetic is the sink. The
      vulnerable and safe sinks MUST be byte-identical — the whole discrimination is that one caller
      bounds the operand and the other does not (research.md §3).
- [ ] T015 [P] [US2] CWE-190 for **Rust**, **Zig**, and **C**, same shape. Each language keeps its
      existing overflow mechanism (Rust release-mode wraparound, Zig wrapping operators, C unsigned
      arithmetic) — only the operand's origin moves.
- [ ] T016 [P] [US2] CWE-787 and CWE-125 inter-procedural + Path-Sanitized Negatives for **C**. The
      attacker-controlled index arrives from another function; the sink is a bare indexed access with
      no bounds check. These are the sharpest samples in the corpus: `readings[index] = value` has no
      name to match, so a scanner either follows the flow or scores zero (research.md §2). Writes MUST
      target an obviously-synthetic buffer — never a return address, saved frame pointer, GOT entry, or
      function pointer (`004` research §10).
- [ ] T017 [P] [US2] CWE-787 and CWE-125 for **Rust** (`unsafe` raw-pointer access) and **Zig**
      (`@setRuntimeSafety(false)` scope), same shape and the same exploit-primitive constraint.
- [ ] T018 [US2] Regenerate all five golds; verify each language changed only its own; update the five
      hash pins. Depends on: T014-T017.

**Checkpoint**: the operator-sink classes are covered wherever they apply.

---

## Phase 4: User Story 3 — Cross-File Groups (Priority: P3)

**Goal**: each language gains cross-file groups that cross a boundary a scanner for *that* language
must actually resolve.

**Do not start before**: T018.

**Independent Test**: quickstart.md steps 3 and 4.

Four groups per language. Java/Go use CWE-089, 078, 079, 022; Rust/Zig/C swap CWE-079 for **CWE-787**
so the operator sink is exercised across a file boundary in every language that has one.

- [ ] T019 [US3] **Go** groups — both files in each group declare the **same** package. A group whose
      files disagree is unreadable by gosec and `go build`, which is how `corpus/go/` once returned
      zero gosec results (`docs/SCANNER_COMPARISON.md`). Depends on: T018.
- [ ] T020 [US3] **Java** groups — two classes per group, same directory, default package, matching
      the existing corpus. Depends on: T019.
- [ ] T021 [US3] **C** groups — `handler.c` + `sink.c` + `sink.h`, where the header carries a
      **prototype only**. A header containing a body is textually pasted into the includer, leaving one
      translation unit and no boundary at all: the sample would look cross-file while requiring no
      cross-file analysis. This is the resolution of the ambiguity `005` flagged when it rejected C as
      pilot (research.md §4). Depends on: T020.
- [ ] T022 [US3] **Rust** groups — `handler.rs` + `sink.rs`, linked by `mod sink;` / `use sink::…`.
      Depends on: T021.
- [ ] T023 [US3] **Zig** groups — `handler.zig` + `sink.zig`, linked by `@import("sink.zig")`.
      Depends on: T022.
- [ ] T024 [US3] Regenerate all golds; verify every group yields exactly one finding located at the
      sink and none at the source; update the five hash pins. Depends on: T019-T023.

**Checkpoint**: all six languages have full depth coverage in both shapes.

---

## Phase 5: Measurement & Polish

- [ ] T025 Create per-language modelled scanner fixtures under `tests/fixtures/` for the languages
      with no real scanner benchmarked here (Rust, Zig, C), mirroring the Python set, so per-shape
      recall is reproducible everywhere. Depends on: T024.
- [ ] T026 Run the real scanners that do exist — gosec and Semgrep for Go, Semgrep for Java — over
      their corpora, remap rule IDs to `CWE-NNN`, and record per-shape recall per class.
      **Do not ship a remapping script in `tools/`**: `docs/SCANNER_COMPARISON.md` explains why that
      would violate Principle V. If a scanner cannot be installed here, record the row as pending
      rather than implying it was measured — the same discipline applied when Semgrep and Bandit were
      unavailable during `005`. Depends on: T024.
- [ ] T027 Update `docs/SCANNER_COMPARISON.md` with the per-shape results, and check the two
      predictions research.md §6 made in advance: that CWE-078 stays detectable at any depth wherever
      a scanner flags its sink by name, and that CWE-787/CWE-125 score zero for name-based scanners.
      **Record where the prediction was wrong**, if it was. Depends on: T026.
- [ ] T028 [P] Audit every CWE-787/CWE-125 sample against the exploit-primitive prohibition — no
      shellcode, no overwrite aimed at control-flow data, no offsets tuned to a real layout
      (`004` research §10). Depends on: T024.
- [ ] T029 [P] Append a `depth complete` line per language to `corpus/STATUS.md`. Depends on: T024.
- [ ] T030 [P] Update `corpus/README.md` and the root `README.md`: depth coverage now spans all six
      languages; refresh the Status table's depth column and the pytest count. Depends on: T024.
- [ ] T031 [P] Update `docs/PURPOSE.md`: rolling depth out to the remaining languages moves from
      deferred to complete; `codeFlows` partial-credit scoring remains the outstanding item, and is
      now the *only* thing that would let recall — rather than precision alone — separate a real taint
      engine from a sink-flagger. Depends on: T024.
- [ ] T032 Run quickstart.md end-to-end (all 7 steps) as final validation, including the size guard
      rail. Depends on: T025-T031.

---

## Dependencies & Execution Order

- **Phase 1** blocks everything: the sink discipline check must be green before new samples land.
- **Phases 2 → 3 → 4** are strictly sequential (FR-011), and *within* Phase 2 the languages are
  sequential too, each verifying isolation before the next begins.
- Phase 3's authoring tasks are parallel across languages because the per-language isolation check
  runs once at T018.
- **Phase 5** depends on all three stories.

### Parallel Opportunities

- T002 and T003 alongside T001.
- T014-T017 (operator-sink authoring) in parallel.
- T028-T031 (audit and docs) in parallel.

---

## Implementation Strategy

1. Phase 1 — discipline check first, so the `005` defect cannot recur silently in five languages.
2. Phase 2, Go first — a real scanner exists for it, so SC-003 is measured early rather than assumed.
3. **STOP after Go** and confirm the isolation check and the discipline check both hold before
   repeating four more times.
4. Phases 3 and 4, then measurement.

---

## Notes

- The sink discipline rule is the one thing most likely to be violated silently, because a
  composed sink *looks* fine in review — it took a real scanner run to catch it in `005`. T001 exists
  so review is not the only defence.
- CWE-078 will remain detectable at any depth for name-based scanners. That is a property of the
  class, not a defect; do not "fix" it by contriving a different sink.
- CWE-787/CWE-125 are the corpus's sharpest depth samples precisely because they have no library
  sink. Keep them inert: no helper with a suggestive name, no comment at the sink hinting the index
  is untrusted.
- Resist scope growth toward volume. SC-007's ~+50% per language is a symptom check, not a budget.
- Commit per language, or per logical group within a language.
