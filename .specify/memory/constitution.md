<!--
Sync Impact Report
- Version change: 1.0.0 → 1.1.0
- Modified principles: none renamed/removed
- Added sections: "Corpus Scope & Language Rollout" (new subsection under Data & Artifact
  Standards)
- Removed sections: none
- Clarified: this repository (/home/bill/src/synth) is the canonical home for the synthetic
  corpus and evaluation harness; reference/planning material may originate from adjacent
  directories but implementation lives here.
- Templates checked for alignment:
  - .specify/templates (read at runtime by dependent commands; not modified by this command per
    scope guard) — no direct conflicts identified with the principles below.
- Follow-up TODOs: none
-->

# Synth Constitution

## Core Principles

### I. Gold Standard Supremacy
The gold-standard SARIF file is the single source of truth for every True Positive, False
Positive, and False Negative determination. Comparators MUST NOT special-case, filter, or
post-process results to make any individual scanner appear more accurate. Matching state (e.g.
a "matched" flag on a gold finding) MUST be scoped to a single evaluation run and MUST NOT leak
across scanners or runs. Any change to how ground truth is derived or interpreted MUST be
reviewed as a change to the evaluation contract itself, not as an implementation detail.

**Rationale**: The entire value of the harness is trustworthy scanner comparison. If the ground
truth can be silently reinterpreted per scanner, precision/recall/F1 numbers become
un-auditable and the tool loses its reason to exist.

### II. Deterministic, Reproducible Comparison
Given the same gold SARIF, scanner SARIF, and tolerance configuration, the evaluator MUST
produce identical TP/FP/FN/precision/recall/F1 output on every run. Matching logic MUST NOT
depend on dictionary/set iteration order, wall-clock time, randomness, or filesystem ordering.
Any algorithm change that alters matching semantics (e.g. how proximity within a line-tolerance
window is computed, or how ties are broken) MUST be called out explicitly in review and MUST NOT
ship as an incidental refactor.

**Rationale**: This tool exists to produce comparable, defensible benchmark numbers across
scanners and over time; non-determinism silently invalidates every prior result.

### III. CLI-First, Pipeline-Native
Every evaluation capability MUST be reachable from the CLI with explicit, documented arguments
(gold path, scanner path, tolerance, and any future config). Input is files/args, output is
stdout as machine-readable JSON; errors and usage problems go to stderr with a non-zero exit
code. No capability may exist only as an internal function callable solely from other Python
code — if it matters for evaluation, it must be scriptable from a CI/CD pipeline without a
wrapper.

**Rationale**: The stated design goal is direct integration into CI/CD; a capability that only
works interactively defeats that purpose.

### IV. Test-First for Scoring Logic (NON-NEGOTIABLE)
Any code that affects TP/FP/FN classification, tolerance-window matching, or metric computation
(precision/recall/F1) MUST have tests written and reviewed before the implementation change
lands. Required coverage includes: empty gold/scanner sets, duplicate rule_id+uri pairs,
exact-boundary tolerance cases (off-by-one at the tolerance edge), multiple scanner findings
competing for one gold finding, and malformed/missing SARIF fields (e.g. missing startLine).
Red-Green-Refactor applies: the test must fail against the old logic before the fix is written.

**Rationale**: This is a scoring engine — a silent off-by-one or ordering bug doesn't crash, it
just quietly corrupts every benchmark result downstream, which is far more dangerous than a
visible failure.

### V. Standards-Compliant, Explicit Extension
SARIF v2.1.0 is the canonical interchange format; the parser MUST accept spec-valid SARIF
without requiring scanner-specific pre-processing. Any taxonomy normalization (e.g. equating
CWE-502 to an ATLAS technique ID such as AML.T0010) MUST be an explicit, configurable mapping —
never a hardcoded, undocumented substitution inside the matching loop. Extensions such as
inter-procedural taint-flow diffing (via `codeFlows`/`threadFlows`) MUST be additive: they may
award partial credit or richer scoring, but MUST NOT change the baseline sink-proximity TP/FP/FN
result when the extension is disabled.

**Rationale**: The harness is explicitly designed to grow (polyglot/microservice taint tracking
is called out as a near-term direction); baseline scoring must stay stable and predictable while
that growth happens.

## Data & Artifact Standards

All vulnerable-code samples, gold-standard SARIF files, and scanner fixtures used by this
project MUST be synthetic or explicitly sanitized — never derived from real, exploitable
production systems, and never containing live credentials or secrets. Gold-standard SARIF files
are versioned artifacts: once used to produce a published benchmark result, a gold file MUST NOT
be silently edited in place — corrections require a new version and a note on what changed and
why, so historical benchmark numbers remain interpretable. All SARIF artifacts MUST validate as
SARIF v2.1.0.

### Corpus Scope & Language Rollout
This repository's first deliverable is a full synthetic vulnerable-code corpus (paired with its
gold-standard SARIF) covering **Java, Go, and Python**. These three languages MUST reach full
corpus coverage — representative vulnerability classes, gold-standard findings, and passing
evaluation-harness tests — before work begins on any additional language. Additional languages
MUST be added incrementally, one at a time, each brought to the same coverage bar as Java/Go/
Python before the next is started; a partially-covered fourth language MUST NOT block or dilute
review attention from completing the initial three. Corpus work for a language MUST be
represented as its own spec/plan/tasks cycle (`/speckit-specify` etc.) rather than folded
silently into unrelated changes.

## Development Workflow & Quality Gates

Changes to matching, scoring, or metric-computation code MUST include the tests required by
Principle IV in the same change, and a reviewer MUST confirm the tests fail without the fix.
Changes that alter CLI arguments, output JSON shape, or exit-code behavior MUST update any
CI/CD-facing documentation in the same change, since downstream pipelines parse this output
directly. Spec Kit artifacts (spec.md, plan.md, tasks.md) for a feature MUST be checked against
these principles during `/speckit-analyze` or equivalent review before implementation is
considered complete.

## Governance

This constitution supersedes ad hoc practice for this project. Amendments are made by editing
this file, incrementing the version per the rules below, and recording the change in a Sync
Impact Report comment at the top of the file. MAJOR bumps cover backward-incompatible principle
removal or redefinition; MINOR bumps cover new principles or materially expanded guidance; PATCH
bumps cover clarifications and wording fixes. Every pull request touching evaluation/matching
logic, CLI surface, or SARIF handling MUST be checked against the Core Principles above; any
deviation must be justified in the PR description or rejected. Simplicity and the standards
compliance in Principle V take precedence over convenience shortcuts.

**Version**: 1.1.0 | **Ratified**: 2026-09-03 | **Last Amended**: 2026-09-03
