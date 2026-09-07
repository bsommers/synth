# Implementation Plan: CodeFlows Partial-Credit Scoring & ATT&CK/ATLAS Mapping

**Branch**: `007-codeflows-partial-credit` | **Date**: 2026-09-07 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/007-codeflows-partial-credit/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

Add a new, additive scoring tool that reads `codeFlows`/`threadFlows` from a scanner's SARIF
output and, for findings on the corpus's inter-procedural/cross-file depth samples that already
qualify as a baseline true positive, reports whether the reported flow's endpoints actually match
the gold source and gold sink — separating a real taint tracer from a sink-flagger without
touching the existing sink-proximity comparator. Bundled with it: an explicit, versioned mapping
from every corpus CWE class to MITRE ATT&CK and/or MITRE ATLAS technique IDs, and the ability to
aggregate scoring results by technique. Achieving this requires one small, additive extension to
the corpus itself: a `SOURCE: CWE-XXX` marker (parallel to the existing `GOLD: CWE-XXX` sink
marker) recorded at the untrusted-input line of every existing depth sample, so `generate_gold.py`
can emit a `codeFlows` object on each depth-eligible gold finding. `tools/evaluate_scanner.py` is
not modified at all — the precedent `tools/recall_by_shape.py` already set for depth-shape
reporting is followed again here.

## Technical Context

**Language/Version**: Python >=3.11 (matches `pyproject.toml`), stdlib-only implementation
consistent with every existing `tools/*.py`.

**Primary Dependencies**: None beyond the standard library for the tools themselves; `pytest` for
tests (existing dev dependency group).

**Storage**: Flat files only — SARIF v2.1.0 JSON (`corpus/<language>/gold.sarif.json`, scanner
output files) and a new Markdown data table (`corpus/TECHNIQUE_MAPPING.md`), consistent with the
rest of the corpus (no database).

**Testing**: `pytest`, split into `tests/unit/` (pure function tests for the new tools) and
`tests/contract/` (CLI-contract and corpus-invariant tests), matching the existing layout.

**Target Platform**: Linux/CI, CLI-invoked — same as every existing `tools/*.py` script.

**Project Type**: Single Python CLI-tool project (existing repository layout; no new top-level
project).

**Performance Goals**: Not a bottleneck — runs against a corpus of a few hundred findings per
language; existing tools already complete in well under a second and this feature does not change
that order of magnitude.

**Constraints**: Per constitution Principle V, this feature MUST NOT alter
`tools/evaluate_scanner.py`'s baseline TP/FP/FN/precision/recall/F1 output, with or without the
new capability invoked. Per Principle IV, the new tool's matching/scoring logic MUST be test-first.
Per Principle II, all new output MUST be deterministic (no iteration-order or wall-clock
dependence).

**Scale/Scope**: Adds one `SOURCE:` marker to each of the ~60 existing depth-sample
files/groups across 6 languages (specs/005, specs/006), regenerates 6 `gold.sarif.json` files
(additive `codeFlows` field only — no finding added, removed, or relocated), adds one new
Markdown mapping table covering the full CWE taxonomy (~23 classes at most per language), and adds
two new `tools/*.py` scripts plus their tests.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Gold Standard Supremacy** — PASS. The gold SARIF remains the single source of truth; this
  feature adds a `codeFlows` field to existing gold findings (the expected source-to-sink path) but
  does not change any finding's rule_id/uri/line, does not add or remove findings, and introduces
  no scanner-specific special-casing.
- **II. Deterministic, Reproducible Comparison** — PASS (see research.md Decision 3): the "any
  matching threadFlow" rule is order-independent, so re-running the new tool against the same
  inputs always yields the same flow-outcome classification.
- **III. CLI-First, Pipeline-Native** — PASS: both new capabilities (flow scoring, technique
  aggregation/validation) are exposed as documented CLI tools with explicit arguments, JSON to
  stdout, non-zero exit on error — same contract style as `evaluate_scanner.py`.
- **IV. Test-First for Scoring Logic (NON-NEGOTIABLE)** — GATE, addressed in tasks.md: tests for
  the new flow-outcome classification (per FR-011's enumerated cases) must be written and shown to
  fail before the classification logic is implemented.
- **V. Standards-Compliant, Explicit Extension** — PASS: the ATT&CK/ATLAS mapping is an explicit,
  versioned, external data table (`corpus/TECHNIQUE_MAPPING.md`), never a hardcoded substitution in
  a matching loop; the `codeFlows` extension is additive and implemented as a separate tool so it
  provably cannot change baseline scoring — `tools/evaluate_scanner.py` has zero lines changed by
  this feature (verified by `tests/contract/test_gold_files_unchanged.py`'s sibling check on the
  comparator script itself, added in tasks.md).
- **Corpus Scope & Language Rollout** — N/A: this feature does not add a language; it extends
  existing depth samples in place, one small marker each, applied uniformly across all six already-
  complete languages (no rollout ordering is implicated since no language is left partially done).
- **Data & Artifact Standards (gold files are versioned)** — ADDRESSED: regenerating
  `gold.sarif.json` after adding `SOURCE:` markers changes those files' bytes, so the pinned hashes
  in `tests/contract/test_gold_files_unchanged.py` MUST be updated deliberately, once, for all six
  languages in the same change, with a note on what changed and why (adding `codeFlows`, not
  correcting any TP/FP/FN fact) — mirroring exactly how that test was updated when `005`/`006`
  landed.

No violations requiring the Complexity Tracking table.

## Project Structure

### Documentation (this feature)

```text
specs/007-codeflows-partial-credit/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
│   ├── cli-score-codeflows.md
│   └── cli-technique-mapping.md
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
tools/
├── evaluate_scanner.py       # UNCHANGED by this feature
├── generate_gold.py          # extended: SOURCE: marker collection, codeFlows emission
├── recall_by_shape.py        # UNCHANGED by this feature
├── score_codeflows.py        # NEW: flow-fidelity scoring, per-technique aggregation
└── technique_mapping.py      # NEW: loads/validates corpus/TECHNIQUE_MAPPING.md

corpus/
├── TAXONOMY.md                # UNCHANGED
├── TECHNIQUE_MAPPING.md        # NEW: CWE -> ATT&CK/ATLAS technique ID table
└── <language>/
    ├── gold.sarif.json         # regenerated: adds codeFlows to depth-eligible findings only
    ├── cwe-*/vuln_interproc_*.py (.go/.rs/.zig/.c...)   # + one new SOURCE: marker each
    └── cwe-*/vuln_crossfile_*/…                          # + one new SOURCE: marker each

tests/
├── unit/
│   ├── test_score_codeflows.py     # NEW
│   ├── test_technique_mapping.py   # NEW
│   └── test_generate_gold.py       # extended: SOURCE marker + codeFlows emission cases
└── contract/
    ├── test_gold_files_unchanged.py     # hashes updated (all 6 languages, one deliberate move)
    └── test_evaluate_scanner_unchanged.py  # NEW: pins evaluate_scanner.py's own file hash
```

**Structure Decision**: Single existing Python CLI-tool project. No new project or directory
layout is introduced — this feature adds two sibling scripts under the existing flat `tools/`
directory (following the `recall_by_shape.py` precedent of a separate script rather than editing
the baseline comparator) and one new data file under the existing `corpus/` directory, with tests
split across the existing `tests/unit/` and `tests/contract/` directories.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

*(No violations — complexity tracking table omitted)*
