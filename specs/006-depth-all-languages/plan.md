# Implementation Plan: Depth Samples for the Remaining Five Languages

**Branch**: `006-depth-all-languages` | **Date**: 2026-09-06 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/006-depth-all-languages/spec.md`

## Summary

Complete the depth rollout Python piloted in `005`: add inter-procedural and cross-file samples to
Java, Go, Rust, Zig, and C, for the 56 classes that are both applicable and flow-bearing. No tooling
changes — the generator, layout contract, marker format, and per-shape recall tool all already
support depth samples. This is corpus content plus three pieces of judgment the pilot never faced.

1. **Memory-safety classes (CWE-787, CWE-125) are included, and are the best samples in the corpus**
   (research.md §2). Every other class has a *library sink* a name-based scanner can flag with no
   analysis at all — which is why CWE-078 stays detectable at any depth. An indexed access has no
   name to match: `readings[index] = value` is textually identical to every safe array write in the
   program. For these classes, following the flow is not one signal among several, it is the only
   one. A scanner either does the analysis or scores zero.

2. **CWE-190 is included, on the negative's strength** (research.md §3). This one is arguable and the
   argument is recorded: its sink *is* locally recognizable ("a multiplication feeding an
   allocation"), so the vulnerable sample alone proves little. But the vulnerable and safe versions
   have byte-identical sinks — the only difference is whether an earlier function bounded the
   operand — so a locally-flagging scanner takes a false positive on the Path-Sanitized Negative.
   Discrimination through precision, exactly the mechanism the sink-only gold design was built for.

3. **"Cross-file" is defined per language** (research.md §4), and two definitions are load-bearing
   rather than stylistic. **C**: the boundary is a *translation unit*, not a file — a header-only
   split is fake, because `#include` pastes the body in and leaves one TU after preprocessing, so
   the sink body lives in a separate `.c` and the header carries a prototype only. This resolves the
   ambiguity `005` flagged when it rejected C as pilot. **Go**: both files in a group must declare
   the same package, because gosec and `go build` reject a directory whose files disagree — a
   constraint `docs/SCANNER_COMPARISON.md` already records as having produced zero gosec results
   once before.

Along the way, `005`'s central rule is **sharpened, not weakened** (research.md §1). "The sink must
receive rather than build the dangerous value" would exclude both operator-sink classes outright, so
the operative principle becomes: *the sink must not contain any construct that reveals the value's
untrusted origin.* String composition at the sink stays forbidden — that is the evidence, and its
presence is what made `005`'s first cut of cross-file samples measurably easier than its
single-function ones. Arithmetic and indexing are permitted, because they are inert on their own.

Scope: 156 new files, each language growing ~41-47%, all inside SC-007's guard rail.

## Technical Context

**Language/Version**: Java, Go, Rust, Zig, and C for corpus content — authoring targets only. No
compiler or toolchain is added; this repository has never compiled a sample and does not start now.
Tooling remains Python 3.11, stdlib-only.

**Primary Dependencies**: None new. The generator, `tools/recall_by_shape.py`, the layout contract,
and the marker format all already handle depth samples in any language.

**Storage**: N/A — plain text/JSON committed to the repository.

**Testing**: `pytest`. One test file changes shape: `005`'s Python-AST-based sink check is
generalized into `tests/contract/test_depth_sink_discipline.py`, covering all six languages via a
per-language token check rather than five new grammars (research.md §5). The existing gold-file hash
pin gains five deliberate updates, one per language as it completes. No generator or comparator tests
change, because neither tool changes.

**Target Platform**: Linux CI runner with Python 3.11 — unchanged.

**Project Type**: Single project — corpus content plus one generalized contract test.

**Performance Goals**: Not performance-sensitive.

**Constraints**:

- **`tools/generate_gold.py` and `tools/evaluate_scanner.py` MUST NOT change.** If either seems to
  need editing, a sample has been misnamed or mislaid out — the contract already covers every shape
  this feature adds.
- **Per-language isolation**: adding samples to one language must leave the other five gold files
  byte-identical (FR-009/SC-006), verified as each language completes so a regression is always
  attributable to the language that caused it.
- **The two layout constraints in research.md §4 are correctness requirements**, not style: a C
  header containing a body silently collapses its group into a single translation unit, and a Go
  group whose files disagree on package is unreadable by real Go tooling. Both are checked.
- **Exploit-primitive prohibition** (from `004`) carries over unchanged to the CWE-787/125 samples:
  writes target an obviously-synthetic buffer, never a return address, saved frame pointer, GOT
  entry, or function pointer.

**Scale/Scope**: Per research.md §6 — Java 28 files, Go 28, Rust 32, Zig 32, C 36 (its groups carry a
header). 156 total; Java 63→91, Go 63→91, Rust 78→110, Zig 77→109, C 76→112.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | Gold stays generated from in-source markers; one marker per group, one finding at the sink. Unchanged from `005`. | PASS |
| II. Deterministic, Reproducible Comparison | No generator change at all. Determinism verified per language by the existing two-run check, and pinned by hash for all six. | PASS |
| III. CLI-First, Pipeline-Native | No CLI surface change: no new flag, argument, tool, or language value. | PASS |
| IV. Test-First for Scoring Logic (NON-NEGOTIABLE) | `evaluate_scanner.py` and `generate_gold.py` are both untouched, so nothing affecting TP/FP/FN classification, tolerance matching, or metric computation changes. The one test that changes is a corpus-content assertion, not scoring logic. | PASS |
| V. Standards-Compliant, Explicit Extension | Findings remain single-location, spec-valid SARIF v2.1.0 of unchanged shape; `codeFlows` partial-credit scoring stays deferred, so the baseline sink-proximity result is untouched exactly as this principle requires. | PASS |
| Data & Artifact Standards | All samples synthetic. The CWE-787/125 additions inherit `004`'s exploit-primitive prohibition and are audited against it — the one class of sample where "demonstrates the flaw" and "is the exploit" sit closest together. | PASS |
| Corpus Scope & Language Rollout | Languages are rolled out strictly one at a time (FR-011), each reaching complete depth coverage before the next begins — the same discipline every prior corpus feature used, applied here to the depth dimension. | PASS |
| Development Workflow & Quality Gates | No CLI-argument-shape, output-JSON-shape, or exit-code change. The layout addendum adds per-language rules and relaxes nothing; every corpus valid before remains valid. | PASS |

No violations identified. Complexity Tracking table is not applicable.

**Post-Phase 1 re-check**: `data-model.md` adds **no field and changes no type** — it records two
concepts (Language Cross-File Boundary, Operator Sink) and sharpens one existing rule. The sharpening
is the only thing worth re-examining against the gates, and it survives: it *narrows* what may appear
at a sink to "nothing revealing the value's origin", which is strictly more precise than `005`'s
formulation and admits the operator-sink classes on their merits rather than by exception. Gate still
PASSES.

## Project Structure

### Documentation (this feature)

```text
specs/006-depth-all-languages/
├── plan.md              ├── research.md        ├── data-model.md
├── quickstart.md        ├── checklists/requirements.md
├── contracts/corpus-layout-multilang-depth-addendum.md
└── tasks.md             # /speckit-tasks output
```

### Source Code (repository root)

```text
corpus/
├── TAXONOMY.md          # note only: per-language depth coverage; NO column or value changes
├── STATUS.md            # gains one "depth complete" line per language as it lands
├── python/              # unchanged — already complete
└── java/ go/ rust/ zig/ c/
    └── cwe-<id>-<slug>/
        ├── vuln_interproc_1.<ext>        # new, every eligible class
        ├── negative_interproc_1.<ext>    # new, Path-Sanitized Negative
        └── vuln_crossfile_1/             # new, 4 classes per language
            ├── handler.<ext>             #   source side
            ├── sink.<ext>                #   sink side; carries the marker
            └── sink.h                    #   C only: prototype ONLY

tools/                   # ENTIRELY UNCHANGED — generate_gold, evaluate_scanner, recall_by_shape

tests/
├── contract/
│   ├── test_depth_sink_discipline.py     # generalizes 005's Python-AST check to six languages
│   ├── test_gold_files_unchanged.py      # five deliberate hash updates, one per language
│   └── test_python_path_sanitized_discipline.py  # Python-specific parts stay as-is
└── fixtures/                             # per-language modelled scanners where no real one exists
```

**Structure Decision**: No new directories, no tooling changes, no contract relaxations. The only
structural novelty is that a C cross-file group carries three files rather than two — accommodated by
the existing two-file *minimum*, with the header constrained to a prototype so the group does not
collapse into a single translation unit.

## Complexity Tracking

> No Constitution Check violations were identified; this table is not applicable.
