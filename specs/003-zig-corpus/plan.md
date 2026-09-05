# Implementation Plan: Zig Synthetic Vulnerability Corpus

**Branch**: `003-zig-corpus` | **Date**: 2026-09-05 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/003-zig-corpus/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

Extend the synthetic vulnerability corpus with Zig as the fifth language, per the constitution's
language-rollout rule (Java, Go, Python, and Rust already at full coverage). As with Rust, the
real work is taxonomy judgment, not plumbing — `tools/generate_gold.py` and
`tools/evaluate_scanner.py` need no new logic, only a `--language` choices-list entry
(research.md #2/#3). The interesting decision is re-evaluating the four memory-safety classes
(CWE-787, CWE-125, CWE-416, CWE-119) against Zig's *own* safety model — build-mode-dependent
runtime safety checks plus the explicit `@setRuntimeSafety` toggle, not Rust's `unsafe`
keyword/ownership system — rather than assuming Rust's answers carry over (research.md #5). That
independent re-evaluation surfaces a genuine, non-cosmetic difference: Zig's CWE-416 (use-after-
free) and CWE-362 (race condition) need no "Safety-Boundary Negative Sample" at all, unlike Rust's
analogous classes, because Zig's raw pointers and shared state need no distinguishing syntactic
marker to access — there is nothing for a naive scanner to over-flag. Projected result: 23
applicable classes, tying Rust's count, via a materially different mechanism and a narrower
(5-class, not 7-class) false-positive-discipline set.

## Technical Context

**Language/Version**: Zig (current stable release), for the corpus samples themselves — an
authoring target only, not a toolchain this repository's own tooling installs or invokes
(research.md #3, mirroring `002`'s own stance for Rust). Tooling (generator + harness) remains
Python 3.11, stdlib-only, unchanged from `001`/`002`.

**Primary Dependencies**: None beyond the Python standard library for tooling, unchanged from
`001`/`002`. Zig samples are stdlib-only by design (research.md #7/#8's CWE-502/CWE-094 decisions
explicitly avoid invoking Zig's package manager); no `build.zig` manifest is needed since no
sample is ever compiled by this repository's own tooling (research.md #3).

**Storage**: N/A — unchanged from `001`/`002`; plain text/JSON files committed to the repository.

**Testing**: `pytest`, unchanged — `tests/unit/test_generate_gold.py`,
`tests/unit/test_evaluate_scanner.py`, and `tests/contract/test_corpus_self_consistency.py` are
extended to parametrize over `zig` alongside `java`/`go`/`python`/`rust`. A new contract test
mirrors `002`'s `test_rust_unsafe_boundary_discipline.py`, adapted to Zig's narrower
Safety-Boundary Negative set. No new test *logic* is needed in the generator/harness themselves.

**Target Platform**: Linux CI runner with Python 3.11 — unchanged. No Zig toolchain is added to
`.github/workflows/tests.yml`; this repository never compiles or executes Zig samples
(research.md #3).

**Project Type**: Single project — corpus data plus the existing supporting CLI toolset, extended
in place (same Option 1 layout as `001`/`002`, no new top-level structure).

**Performance Goals**: Not performance-sensitive, unchanged from prior languages.

**Constraints**: Every sample MUST be self-contained (no network calls, no external services, no
real credentials, no third-party package dependency — research.md #7/#8), consistent with
`001`/`002`'s constraints. Memory-safety samples specifically MUST demonstrate the vulnerable
*shape* without needing to compile or execute to completion, and MUST NOT depend on an
unrecorded build-mode flag to be vulnerable (spec Edge Cases; research.md #1) — every vulnerable
shape uses an explicit, source-visible construct (`@setRuntimeSafety(false)` or a wrapping
operator), never bare implicit build-mode-dependent behavior.

**Scale/Scope**: Per research.md #5/#6/#9: 23 applicable classes for Zig (20 classes ported from
the existing taxonomy at parity, plus CWE-787/CWE-125/CWE-416 newly included), at 2-3 vulnerable
variants each plus at least one negative sample per class, with 5 classes additionally requiring a
Safety-Boundary Negative Sample (`data-model.md`'s `requires_safety_boundary_negative` flag) —
narrower than Rust's 7-class Unsafe-Boundary set. Comparable in size to Rust's own ~78-file corpus.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | `corpus/zig/gold.sarif.json` is generated once from in-source markers via the same unmodified generator every other language already uses. | PASS |
| II. Deterministic, Reproducible Comparison | No new generator/comparator logic (research.md #2) — vulnerable shapes are chosen specifically to be build-mode-independent (research.md #1), reinforcing determinism at the corpus-content level too. | PASS |
| III. CLI-First, Pipeline-Native | The one code change (`--language` choices list) stays within the existing argparse CLI contract; documented in `contracts/cli-generate-zig-addendum.md`. | PASS |
| IV. Test-First for Scoring Logic (NON-NEGOTIABLE) | No scoring-logic code changes at all — `evaluate_scanner.py` is untouched. The self-consistency contract test is extended to parametrize over `zig`, following the established pattern; no new matching/metric logic requires new red-green-refactor cycles. | PASS |
| V. Standards-Compliant, Explicit Extension | `corpus/zig/gold.sarif.json` validates against the same SARIF v2.1.0 structural check every language's gold file already passes; no new taxonomy mapping introduced. | PASS |
| Data & Artifact Standards | All Zig samples synthetic, no real secrets; memory-safety samples reviewed against "no actually-exploitable/actually-executable-to-corrupt-memory" per research.md #3's confirmation nothing compiles them. | PASS |
| Corpus Scope & Language Rollout | Java, Go, Python, Rust already at full coverage (`corpus/STATUS.md`) before this feature begins; this feature's own User Story 1 MUST reach full coverage before User Story 2 starts, per FR-011 — mirrors the cross-language rollout discipline at the within-feature level, same as `002`. | PASS |
| Development Workflow & Quality Gates | No CLI-argument-shape, output-JSON-shape, or exit-code change beyond the additive `--language` choice. | PASS |

No violations identified. Complexity Tracking table is not applicable.

**Post-Phase 1 re-check**: `data-model.md`'s new field (`VulnerabilityClass.
requires_safety_boundary_negative`) and extended enum value (`Sample.negative_subtype =
safety_boundary`) are additive metadata on existing entities, mirroring `002`'s own precedent for
Rust — they inform corpus-authoring/review guidance, not new generator or harness code paths.
`contracts/cli-generate-zig-addendum.md` is the only contract change, and it's purely additive to
an existing choices list. Gate still PASSES.

## Project Structure

### Documentation (this feature)

```text
specs/003-zig-corpus/
├── plan.md                                   # This file (/speckit-plan command output)
├── research.md                               # Phase 0 output (/speckit-plan command)
├── data-model.md                             # Phase 1 output (/speckit-plan command)
├── quickstart.md                             # Phase 1 output (/speckit-plan command)
├── contracts/
│   └── cli-generate-zig-addendum.md          # Phase 1 output — the only contract change needed
├── checklists/
│   └── requirements.md                       # /speckit-specify output
└── tasks.md                                  # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
corpus/
├── TAXONOMY.md            # extended: Zig column added to the per-class applicability table;
│                          # CWE-787/125/416/119/476/190/362/502/094 rows gain Zig-specific
│                          # reasoning, independently derived from Rust's (research.md #5/#6/#7/#8);
│                          # requires_safety_boundary_negative recorded per class (data-model.md)
├── STATUS.md              # extended: gains a `zig: complete (<date>)` line once this feature's
│                          # own rollout checkpoint passes, appended after rust
├── java/, go/, python/, rust/    # unchanged
└── zig/
    └── cwe-<id>-<slug>/
        ├── vuln_variant_1.zig
        ├── vuln_variant_2.zig
        ├── vuln_variant_3.zig       # only where TAXONOMY.md flags needs_3rd_variant
        ├── negative_1.zig           # ordinary negative, or the class's sole Safety-Boundary
        │                          # Negative Sample where meaningful
        ├── negative_2.zig           # present for classes needing both an ordinary AND a
        │                          # Safety-Boundary Negative Sample
        └── gold.sarif.json          # generated; committed; language-scoped

tools/
├── generate_gold.py      # extended: "zig" added to --language choices (one line;
│                          # contracts/cli-generate-zig-addendum.md). Core generate_gold()
│                          # function itself is unchanged (research.md #2).
└── evaluate_scanner.py   # unchanged — zero language-specific code

tests/
├── unit/                            # unchanged — no Zig-specific cases needed
└── contract/
    ├── test_corpus_self_consistency.py         # extended: parametrize over "zig" too
    └── test_zig_safety_boundary_discipline.py  # new — mirrors
                                                 # test_rust_unsafe_boundary_discipline.py,
                                                 # scoped to Zig's 5-class Safety-Boundary set
```

**Structure Decision**: Extends `001`/`002`'s existing single-project layout (Option 1) with no
new top-level directories. `corpus/zig/` follows the exact `cwe-<id>-<slug>/` pattern every other
language already uses — a fifth language is data content plus one CLI choices-list entry, not new
architecture, reconfirming the premise `002` already established for Rust.

## Complexity Tracking

> No Constitution Check violations were identified; this table is not applicable.
