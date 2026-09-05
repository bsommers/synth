# Implementation Plan: Rust Synthetic Vulnerability Corpus

**Branch**: `002-rust-corpus` | **Date**: 2026-09-05 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/002-rust-corpus/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

Extend the synthetic vulnerability corpus with Rust as the fourth language, per the constitution's
language-rollout rule (Java, Go, Python already at full coverage). This feature's real work is not
plumbing — `tools/generate_gold.py`'s core logic is already language-agnostic, and
`tools/evaluate_scanner.py` has zero language-specific code — but taxonomy judgment: Rust is the
first memory-*unsafe*-capable language in this corpus, so four classes already omitted for Java,
Go, *and* Python for being memory-managed (CWE-787, CWE-125, CWE-416, CWE-119) are explicitly
reconsidered rather than carried forward as omitted (research.md #4), and three classes already
split between Java/Go (`yes`) and Python (`omitted`) are independently re-decided for Rust
(research.md #6). A new, review-guided "Unsafe-Boundary Negative Sample" concept extends the
corpus's existing false-positive discipline to the one new axis Rust introduces: `unsafe` itself is
not a reliable vulnerability signal (research.md #5, FR-007). Projected result: 23 applicable
classes for Rust, the highest of any language in this corpus so far.

## Technical Context

**Language/Version**: Rust 2021 edition, stable channel, for the corpus samples themselves —
authoring target only, not a toolchain this repository's own tooling installs or invokes (research
.md #1). Tooling (generator + harness) remains Python 3.11, stdlib-only, unchanged from `001`.

**Primary Dependencies**: None beyond the Python standard library for tooling, unchanged from
`001`. Rust samples are stdlib-only by design (research.md #7's CWE-502 decision explicitly avoids
introducing this corpus's first third-party crate dependency); no `Cargo.toml`/crate manifest is
needed since no sample is ever compiled by this repository's own tooling (research.md #1).

**Storage**: N/A — unchanged from `001`; plain text/JSON files committed to the repository.

**Testing**: `pytest`, unchanged — the existing `tests/unit/test_generate_gold.py`,
`tests/unit/test_evaluate_scanner.py`, and `tests/contract/test_corpus_self_consistency.py` are
extended to parametrize over `rust` alongside `java`/`go`/`python` (the self-consistency test is
already parametrized per-language per `001`'s own T009), not rewritten. No new test *logic* is
needed — the generator and harness already handle Rust with zero code changes beyond the
`--language` choices list (research.md #3).

**Target Platform**: Linux CI runner with Python 3.11 — unchanged from `001`. No Rust toolchain is
added to `.github/workflows/tests.yml`; this repository never compiles or executes Rust samples
(research.md #1).

**Project Type**: Single project — corpus data plus the existing supporting CLI toolset, extended
in place (same Option 1 layout as `001`, no new top-level structure).

**Performance Goals**: Not performance-sensitive, unchanged from `001`. Adding a 4th language's
~46-49 gold findings to the self-consistency suite has no meaningful effect on the "well under 5
minutes" CI budget `001` already established.

**Constraints**: Every sample MUST be self-contained (no network calls, no external services, no
real credentials, no third-party crate dependency — research.md #7), consistent with `001`'s
constraints and the constitution's Data & Artifact Standards. Memory-safety samples specifically
MUST be written to demonstrate the vulnerable *shape* without needing to compile or execute to
completion (spec Edge Cases; research.md #1 confirms nothing in this repository ever executes
them, so this is a content-authoring discipline, not a CI-enforced sandboxing requirement).

**Scale/Scope**: Per research.md #4/#6/#8: 23 applicable classes for Rust (20 classes ported from
the existing Java/Go/Python taxonomy at parity, plus CWE-787/CWE-125/CWE-416 newly included via
`unsafe`), at 2-3 vulnerable variants each plus at least one negative sample per class (some
classes requiring an additional Unsafe-Boundary Negative Sample per `data-model.md`'s
`requires_unsafe_boundary_negative` flag). Comparable in size to Java/Go's own ~60-90 sample-file
corpora (`001`'s own Scale/Scope estimate), on the higher end given Rust's larger applicable-class
count.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | `corpus/rust/gold.sarif.json` is generated once from in-source markers via the same unmodified generator every other language already uses; matching state is scoped to a single evaluation run, unchanged. | PASS |
| II. Deterministic, Reproducible Comparison | No new generator/comparator logic (research.md #3) — the existing deterministic sort-and-compare behavior applies unchanged to a 4th language's files. | PASS |
| III. CLI-First, Pipeline-Native | The one code change (`--language` choices list) stays within the existing argparse CLI contract; documented in `contracts/cli-generate-rust-addendum.md`. | PASS |
| IV. Test-First for Scoring Logic (NON-NEGOTIABLE) | No scoring-logic code changes at all — `evaluate_scanner.py` is untouched. The self-consistency contract test is extended to parametrize over `rust`, following `001`'s own established test-first pattern for that parametrization; no new matching/metric logic requires new red-green-refactor cycles. | PASS |
| V. Standards-Compliant, Explicit Extension | `corpus/rust/gold.sarif.json` validates against the same SARIF v2.1.0 structural check every language's gold file already passes; no new taxonomy mapping (ATT&CK/ATLAS) introduced. | PASS |
| Data & Artifact Standards | All Rust samples synthetic, no real secrets; memory-safety samples specifically reviewed against "no actually-exploitable/actually-executable-to-corrupt-memory" per research.md #1's confirmation nothing compiles them (spec FR-009, SC-004). | PASS |
| Corpus Scope & Language Rollout | Java, Go, Python already at full coverage (`corpus/STATUS.md`) before this feature begins (spec Assumptions); this feature's own User Story 1 (parity classes) MUST reach full coverage before User Story 2 (memory-safety classes) starts, per FR-011 — mirrors the existing cross-language rollout discipline at the within-feature/user-story level. | PASS |
| Development Workflow & Quality Gates | No CLI-argument-shape, output-JSON-shape, or exit-code change beyond the additive `--language` choice — no CI-facing documentation beyond the addendum contract needs updating. | PASS |

No violations identified. Complexity Tracking table is not applicable.

**Post-Phase 1 re-check**: `data-model.md`'s two new fields
(`VulnerabilityClass.requires_unsafe_boundary_negative`, `Sample.negative_subtype`) are additive
metadata on existing entities, not new machinery — they inform corpus-authoring/review guidance
(`docs/CORPUS.md`), not new generator or harness code paths (research.md #5 confirms
`generate_gold.py`'s existing marker rules already cover Unsafe-Boundary Negative Samples
structurally). `contracts/cli-generate-rust-addendum.md` is the only contract change, and it's
purely additive to an existing choices list. Gate still PASSES.

## Project Structure

### Documentation (this feature)

```text
specs/002-rust-corpus/
├── plan.md                                    # This file (/speckit-plan command output)
├── research.md                                # Phase 0 output (/speckit-plan command)
├── data-model.md                              # Phase 1 output (/speckit-plan command)
├── quickstart.md                              # Phase 1 output (/speckit-plan command)
├── contracts/
│   └── cli-generate-rust-addendum.md          # Phase 1 output — the only contract change needed
├── checklists/
│   └── requirements.md                        # /speckit-specify output
└── tasks.md                                   # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
corpus/
├── TAXONOMY.md            # extended: Rust column added to the per-class applicability table;
│                          # CWE-787/125/416/119/476/190/362/502/094 rows gain Rust-specific
│                          # reasoning (research.md #4/#6/#7/#8); requires_unsafe_boundary_negative
│                          # recorded per class (data-model.md)
├── STATUS.md              # extended: gains a `rust: complete (<date>)` line once this feature's
│                          # own rollout checkpoint passes, appended after the existing three
├── java/, go/, python/    # unchanged
└── rust/
    └── cwe-<id>-<slug>/
        ├── vuln_variant_1.rs
        ├── vuln_variant_2.rs
        ├── vuln_variant_3.rs        # only where TAXONOMY.md flags needs_3rd_variant
        ├── negative_1.rs            # ordinary negative, or the class's sole Unsafe-Boundary
        │                          # Negative Sample where requires_unsafe_boundary_negative
        │                          # is true and no distinct ordinary-negative shape exists
        │                          # (e.g. CWE-416 — research.md #4)
        ├── negative_2.rs            # present for classes needing both an ordinary AND an
        │                          # Unsafe-Boundary Negative Sample
        └── gold.sarif.json          # generated; committed; language-scoped, same as every
                                    # other language

tools/
├── generate_gold.py      # extended: "rust" added to --language choices (one line;
│                          # contracts/cli-generate-rust-addendum.md). Core generate_gold()
│                          # function itself is unchanged (research.md #3).
└── evaluate_scanner.py   # unchanged — zero language-specific code (research.md #3)

tests/
├── unit/
│   ├── test_generate_gold.py      # unchanged logic; existing tests already exercise the
│   │                              # generic generate_gold() function against synthetic
│   │                              # fixtures, not real corpus content
│   └── test_evaluate_scanner.py   # unchanged — no Rust-specific cases needed
└── contract/
    └── test_corpus_self_consistency.py   # extended: parametrize over "rust" alongside the
                                           # existing "java"/"go"/"python" cases (same pattern
                                           # `001`'s own T009 already established per language)
```

**Structure Decision**: Extends `001`'s existing single-project layout (Option 1) with no new
top-level directories. `corpus/rust/` follows the exact `cwe-<id>-<slug>/` pattern every other
language already uses (`contracts/corpus-layout.md`, unchanged) — a new language is data content
plus one CLI choices-list entry, not new architecture, confirming the premise this feature was
commissioned to test.

## Complexity Tracking

> No Constitution Check violations were identified; this table is not applicable.
