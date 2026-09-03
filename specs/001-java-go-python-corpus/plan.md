# Implementation Plan: Java, Go & Python Synthetic Vulnerability Corpus

**Branch**: `001-java-go-python-corpus` | **Date**: 2026-09-03 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-java-go-python-corpus/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

Build a synthetic, gold-annotated vulnerability corpus — Java first, then Go, then Python, per
the constitution's language-rollout rule — covering the CWE Top 25 classes applicable to each
language, with 2-3 vulnerable variants and at least one negative (clean) sample per class. Each
language's samples are annotated in-source with a machine-parseable marker; a small deterministic
generator derives that language's `gold.sarif.json` from the markers, so the code and its ground
truth cannot drift apart. Because the spec's own acceptance criteria (FR-006, SC-001, SC-005,
SC-006) require running "the evaluation harness" against each language's gold file, and no such
harness exists yet in this repository, this plan also builds the minimal CLI comparator needed to
self-validate the corpus — built test-first per the constitution's Principle IV, since it is
scoring logic. The full harness feature (CI wiring, taint-flow partial credit) remains separate,
future work; here it exists only to prove the corpus is internally consistent.

## Technical Context

**Language/Version**: Python 3.11 for all tooling (generator + evaluation harness), stdlib only.
Corpus samples themselves are authored in Java 17 (LTS), Go 1.22, and Python 3.11 respectively —
one deliverable per language, not a tooling choice.

**Primary Dependencies**: None beyond the Python standard library (`json`, `argparse`,
`pathlib`, `dataclasses`, `re`) for the generator/harness, per the constitution's preference for
a small, auditable comparator (Principle II/III). Corpus samples avoid third-party dependencies
so they stay self-contained and runnable in any CI sandbox without network access.

**Storage**: N/A — corpus samples and `gold.sarif.json` files are plain text/JSON files
committed to the repository; no database.

**Testing**: `pytest` for the generator and evaluation-harness comparator logic (Principle IV,
NON-NEGOTIABLE test-first for anything affecting TP/FP/FN classification). A
"self-consistency" contract test per language runs the harness with that language's own gold
file as both inputs and asserts a perfect score.

**Target Platform**: Linux CI runner / any POSIX shell with Python 3.11, a JDK 17, and a Go 1.22
toolchain available — matches the constitution's CLI-first, CI/CD-native principle.

**Project Type**: Single project — a data corpus plus a small supporting CLI toolset (Option 1
layout below).

**Performance Goals**: Not performance-sensitive. Generating gold SARIF and running the
self-consistency check for all three languages' corpora combined should complete in well under 5
minutes on a standard CI runner, so it can run on every change without becoming a bottleneck.

**Constraints**: Every sample MUST be self-contained (no network calls, no external services, no
real credentials) so it is safe to compile/run inside a CI sandbox and stays synthetic per the
constitution's Data & Artifact Standards.

**Scale/Scope**: Per `corpus/TAXONOMY.md` (T004): 20 applicable classes each for Java and Go, 17
for Python (57 total; a few CWE Top 25 classes — e.g. raw buffer/memory-corruption CWEs — have no
idiomatic equivalent in memory-managed Java/Go/Python and are omitted per the spec's edge-case
handling). At exactly 2 vulnerable variants per class by default (3 only where `TAXONOMY.md`
flags `needs_3rd_variant`, per research.md #4) plus 1 negative sample per class, each language
corpus is roughly 60-90 sample files, on the order of 200-250 files total across Java, Go, and
Python.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | Each language's `gold.sarif.json` is generated once from in-source markers and treated as ground truth; the harness reads it read-only and matching state never leaks across languages/scanners (fresh run per language). | PASS |
| II. Deterministic, Reproducible Comparison | Generator and comparator use stdlib only, sort findings by (uri, start_line, rule_id) before comparing, and carry no randomness/wall-clock dependence. | PASS |
| III. CLI-First, Pipeline-Native | Both `generate_gold.py` and `evaluate_scanner.py` are argparse CLIs, JSON to stdout, non-zero exit on error — no capability hidden behind an import-only function. Both now have a written CLI contract (`contracts/cli-generate.md`, `contracts/cli-evaluate.md`), closing `/speckit-analyze` finding D2. | PASS |
| IV. Test-First for Scoring Logic (NON-NEGOTIABLE) | `evaluate_scanner.py`'s matching/metric logic gets a pytest suite (edge cases per the constitution: empty sets, duplicate rule/uri, tolerance boundary, competing matches, missing fields) written before/with the implementation. | PASS — enforced in tasks phase |
| V. Standards-Compliant, Explicit Extension | Gold files validate as SARIF v2.1.0; no CWE→ATT&CK/ATLAS mapping is introduced (explicitly deferred per spec Assumptions) — nothing hardcoded or implied in its place. | PASS |
| Data & Artifact Standards | All samples synthetic, no real secrets; `gold.sarif.json` committed as a versioned artifact per language, not edited silently once relied upon. Generated gold files are now checked against a SARIF v2.1.0 structural validation (research.md #7) before being written, closing `/speckit-analyze` finding D1. | PASS |
| Corpus Scope & Language Rollout | Structure and task sequencing (below) keep Java, Go, Python as three ordered, independently-completable phases; no 4th language introduced here. | PASS |
| Development Workflow & Quality Gates | Generator/harness changes ship with tests; CLI arg/JSON-shape changes get documented in `contracts/`. | PASS |

No violations identified. Complexity Tracking table is not applicable.

**Post-Phase 1 re-check**: data-model.md, contracts/, and quickstart.md introduce no new
dependency, storage, or interface beyond what this table already covers — the marker-format and
corpus-layout contracts are refinements of Principles I/III/V and FR-008, not new capabilities.
Gate still PASSES.

## Project Structure

### Documentation (this feature)

```text
specs/001-java-go-python-corpus/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
corpus/
├── TAXONOMY.md            # pinned CWE Top 25 edition + per-language applicability +
│                          # needs_3rd_variant flags (T004)
├── STATUS.md              # append-only rollout completion log (SC-003; data-model.md)
├── java/
│   └── cwe-<id>-<slug>/
│       ├── vuln_variant_1.java
│       ├── vuln_variant_2.java
│       ├── vuln_variant_3.java        # only where TAXONOMY.md flags needs_3rd_variant
│       ├── negative_1.java
│       └── gold.sarif.json            # generated; committed; language-scoped
├── go/
│   └── cwe-<id>-<slug>/
│       └── ... (same pattern, .go files, own gold.sarif.json)
└── python/
    └── cwe-<id>-<slug>/
        └── ... (same pattern, .py files, own gold.sarif.json)

tools/
├── generate_gold.py      # parses in-source markers → corpus/<lang>/gold.sarif.json
│                          # (contracts/cli-generate.md); validates SARIF v2.1.0 structure
│                          # before writing (research.md #7)
└── evaluate_scanner.py   # gold-vs-scanner SARIF comparator CLI (contracts/cli-evaluate.md)

tests/
├── unit/
│   ├── test_generate_gold.py      # includes SARIF v2.1.0 structural-validation cases
│   └── test_evaluate_scanner.py
└── contract/
    └── test_corpus_self_consistency.py   # runs evaluate_scanner.py per language, own gold vs
                                           # own gold; also asserts schema-structural validity
```

**Structure Decision**: Single project (Option 1). Corpus data lives at the repo root under
`corpus/<language>/cwe-<id>-<slug>/`, one directory per vulnerability class holding that class's
vulnerable variants and negative sample(s) together — this directly satisfies FR-008 (unambiguous
without external docs) and SC-002 (identifiable within 2 minutes). `gold.sarif.json` is
per-language (not one repo-wide file) so each language corpus stays independently loadable and
evaluable per FR-010, and so Go/Python work can start without touching Java's already-completed
artifact. Supporting tooling lives in `tools/` (generator + harness), kept separate from `corpus/`
so corpus directories contain only the deliverable data a scanner integrator needs.

## Complexity Tracking

> No Constitution Check violations were identified; this table is not applicable.
