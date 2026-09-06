# Implementation Plan: C Synthetic Vulnerability Corpus

**Branch**: `004-c-corpus` | **Date**: 2026-09-06 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/004-c-corpus/spec.md`

## Summary

Extend the synthetic vulnerability corpus with C as the sixth language, per the constitution's
language-rollout rule (Java, Go, Python, Rust, and Zig already at full coverage). As with Rust and
Zig, the real work is taxonomy judgment, not plumbing — `tools/generate_gold.py` and
`tools/evaluate_scanner.py` need no new logic, only a `--language` choices-list entry (research.md
§3).

Two decisions carry this feature, and both were genuinely open going in:

1. **CWE-119 was reconsidered on the merits and still omitted** (research.md §5) — but for the first
   time against a real counter-argument. C's unbounded-library-function family (`strcpy`, `strcat`,
   `sprintf`) has no counterpart in Rust or Zig and looked like a distinguishable third shape. It
   loses because every concrete instance still lands as an out-of-bounds write or read, because
   mechanism variety is what the *variant* system already expresses, and because its one genuinely
   novel property — being flaggable by name — is precisely what decision (2) measures. Promoting it
   would double-count that distinction and break the one-marker-per-sample gold contract.

2. **C's false-positive-discipline axis is neither predecessor's** (research.md §1/§2). Rust gates
   danger behind the `unsafe` keyword and Zig behind `@setRuntimeSafety(false)`; both are greppable
   syntactic markers, which is what made an Unsafe-/Safety-Boundary Negative Sample meaningful. C
   has **no such marker at all** — `buf[i] = x` looks identical whether `i` is checked or attacker-
   controlled. What survives is the *purpose*, not the mechanism: the cheap heuristic a C scanner
   actually uses is the **banned-function list** (flawfinder, RATS, cppcheck, CERT C, SDL
   `banned.h`), where a sound `strcpy` into a provably-large-enough destination is indistinguishable
   *by name* from an overflowing one. C's analog is therefore keyed to a library-call name, entity
   **Dangerous-Function Negative Sample**, flag `requires_dangerous_function_negative`.

The resulting boundary set is **4 classes** (CWE-787, CWE-125, CWE-502, CWE-078) — the narrowest of
the three and, importantly, **not a subset of either other set**: it drops CWE-476 and CWE-094 that
*both* predecessors flag, and adds CWE-078 that neither does, because `system()` is on every real C
banned list while `std::process::Command` and `std.process.Child` are on none. That asymmetry is the
strongest available evidence the set was derived rather than inherited (research.md §8/§9).

Projected result: 23 applicable classes, tying Rust's and Zig's counts by independent arithmetic,
via a third distinct mechanism and a third distinct discipline set (7 → 5 → 4).

## Technical Context

**Language/Version**: Standard C (C99 or later) for the corpus samples themselves — an authoring
target only, not a toolchain this repository installs or invokes (research.md §4, mirroring `002`'s
and `003`'s stance). C99+ is required so the existing `// GOLD: CWE-XXX` line-comment marker is valid
without a second marker regex (research.md §3). Tooling (generator + harness) remains Python 3.11,
stdlib-only, unchanged from `001`/`002`/`003`.

**Primary Dependencies**: None beyond the Python standard library for tooling. C samples are **ISO C
first, POSIX where a class cannot be expressed without it, nothing beyond POSIX** — no third-party
library, package manager, or platform-specific extension (research.md §4). POSIX is genuinely
required by four classes: CWE-078's safe counterpart (`execv`), CWE-362 (`pthread`), CWE-276
(`chmod`/`open`), and CWE-918 (sockets). An ISO-C-only rule was drafted first and rejected as
decorative, since it would have been silently violated by those four classes.

Note this scoping rule is about portability and reviewability, and carries **no** weight in any
taxonomy decision. In particular, CWE-094's `false` boundary flag rests on the taxonomic argument
that `dlopen`-with-an-attacker-path is CWE-114/CWE-427 rather than CWE-094 — not on `dlopen` being
POSIX. An earlier draft had that backwards and is corrected in research.md §6/§9.

**Storage**: N/A — unchanged; plain text/JSON files committed to the repository.

**Testing**: `pytest`, unchanged — `tests/contract/test_corpus_self_consistency.py` is extended to
parametrize over `c` alongside the five existing languages. A new contract test mirrors `002`'s
`test_rust_unsafe_boundary_discipline.py` and `003`'s `test_zig_safety_boundary_discipline.py`,
adapted to C's by-name axis and its four-class set — including explicit assertions that CWE-078 *is*
in the set and that CWE-476/CWE-094 are *not*, so a future edit that silently "harmonizes" C's set
with a predecessor's fails loudly. No new test *logic* is needed in the generator/harness themselves.

**Target Platform**: Linux CI runner with Python 3.11 — unchanged. No C compiler or build system is
added to `.github/workflows/tests.yml`; this repository never compiles or executes C samples
(research.md §4).

**Project Type**: Single project — corpus data plus the existing supporting CLI toolset, extended in
place (same Option 1 layout as `001`/`002`/`003`, no new top-level structure).

**Performance Goals**: Not performance-sensitive, unchanged from prior languages.

**Constraints**: Every sample MUST be self-contained (no network calls, no external services, no real
credentials, no third-party dependency), consistent with prior languages' constraints. Two
C-specific constraints are additionally binding:

- **No exploit primitives** (research.md §10, FR-009). C's canonical CWE-787/125/416 shapes are also
  the canonical shapes of weaponizable primitives, so samples are prohibited from containing
  shellcode, an overwrite crafted to land on a return address / saved frame pointer / GOT entry /
  function pointer, ROP scaffolding, or any offset tuned to a real memory layout. Out-of-bounds
  writes target obviously-synthetic local buffers only. This gap is narrower in C than in any prior
  language, so it carries a dedicated audit task and a dedicated quickstart step (step 7).
- **Source-visible vulnerability, no undefined-behavior dependence** (spec Edge Cases; research.md
  §6). CWE-190 uses **unsigned** wraparound, which the standard defines, rather than signed overflow,
  which is UB a compiler may optimize away — so no sample's vulnerable/safe status depends on a
  compiler, version, optimization level, or implementation-defined behavior. This is the direct C
  analog of `003`'s build-mode-independence rule.

**Scale/Scope**: Per research.md §8: 23 applicable classes; 49 vulnerable variants (3 each for
CWE-079/089/078, 2 each for the other 20); 27 negative samples (one per class, plus a second for each
of the 4 Dangerous-Function classes); 76 sample files plus one generated `gold.sarif.json`.
Comparable in size to Rust's and Zig's corpora.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | `corpus/c/gold.sarif.json` is generated once from in-source markers via the same unmodified generator every other language already uses. Reinforced by research.md §5's fourth CWE-119 argument: two overlapping ground-truth findings on a single `strcpy` sink would make scoring ambiguous, which is itself a reason the class stays omitted. | PASS |
| II. Deterministic, Reproducible Comparison | No new generator/comparator logic (research.md §3). Strengthened at the corpus-content level: CWE-190 uses defined unsigned wraparound rather than UB signed overflow, and nothing is compiled (research.md §4), so no sample's status depends on compiler/optimization behavior. | PASS |
| III. CLI-First, Pipeline-Native | The one code change (`--language` choices list) stays within the existing argparse CLI contract; documented in `contracts/cli-generate-c-addendum.md`. | PASS |
| IV. Test-First for Scoring Logic (NON-NEGOTIABLE) | No scoring-logic code changes at all — `evaluate_scanner.py` is untouched. The self-consistency contract test is extended to parametrize over `c`, following the established pattern; no new matching/metric logic requires new red-green-refactor cycles. | PASS |
| V. Standards-Compliant, Explicit Extension | `corpus/c/gold.sarif.json` validates against the same SARIF v2.1.0 structural check every language's gold file already passes; no new taxonomy mapping introduced. | PASS |
| Data & Artifact Standards | All C samples synthetic, no real secrets. The memory-safety samples get an explicit exploit-primitive prohibition (research.md §10) with its own audit task and quickstart step — a stricter reading than prior languages needed, because C is where "demonstrates the flaw" and "is the exploit" sit closest together. | PASS |
| Corpus Scope & Language Rollout | Java, Go, Python, Rust, and Zig already at full coverage (`corpus/STATUS.md`) before this feature begins; this feature's own User Story 1 MUST reach full coverage before User Story 2 starts, per FR-011 — mirrors the cross-language rollout discipline at the within-feature level, same as `002`/`003`. | PASS |
| Development Workflow & Quality Gates | No CLI-argument-shape, output-JSON-shape, or exit-code change beyond the additive `--language` choice. | PASS |

No violations identified. Complexity Tracking table is not applicable.

**Post-Phase 1 re-check**: `data-model.md` adds a third per-language boundary field
(`VulnerabilityClass.requires_dangerous_function_negative`) and a fourth `Sample.negative_subtype`
enum value (`dangerous_function`), both additive metadata on existing entities, mirroring `002`'s and
`003`'s precedents. The decision *not* to overload Zig's `requires_safety_boundary_negative` field is
recorded in `data-model.md` with rationale: that field asserts a class depends on a safety-check
toggle, which no C shape does, and reusing it would erase the structural distinction between a
keyword region, a safety toggle, and a call name. Three parallel booleans is the honest encoding.
`contracts/cli-generate-c-addendum.md` is the only contract change, and it is purely additive to an
existing choices list. Gate still PASSES.

## Project Structure

### Documentation (this feature)

```text
specs/004-c-corpus/
├── plan.md                                # This file (/speckit-plan command output)
├── research.md                            # Phase 0 output (/speckit-plan command)
├── data-model.md                          # Phase 1 output (/speckit-plan command)
├── quickstart.md                          # Phase 1 output (/speckit-plan command)
├── contracts/
│   └── cli-generate-c-addendum.md         # Phase 1 output — the only contract change needed
├── checklists/
│   └── requirements.md                    # /speckit-specify output
└── tasks.md                               # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
corpus/
├── TAXONOMY.md            # extended: C column added to the per-class applicability table;
│                          # CWE-787/125/416/119/476/190/362/502/094/078 rows gain C-specific
│                          # reasoning, independently derived (research.md §5/§6);
│                          # requires_dangerous_function_negative recorded per class (data-model.md)
├── STATUS.md              # extended: gains a `c: complete (<date>)` line once this feature's own
│                          # rollout checkpoint passes, appended after zig
├── java/, go/, python/, rust/, zig/    # unchanged
└── c/
    └── cwe-<id>-<slug>/
        ├── vuln_variant_1.c
        ├── vuln_variant_2.c
        ├── vuln_variant_3.c        # only where TAXONOMY.md flags needs_3rd_variant
        ├── negative_1.c            # ordinary negative
        ├── negative_2.c            # only for the 4 classes needing a Dangerous-Function Negative
        └── gold.sarif.json         # generated; committed; language-scoped

tools/
├── generate_gold.py      # extended: "c" added to --language choices (one line;
│                         # contracts/cli-generate-c-addendum.md). Core generate_gold()
│                         # function itself is unchanged (research.md §3).
└── evaluate_scanner.py   # unchanged — zero language-specific code

tests/
├── unit/                                       # unchanged — no C-specific cases needed
└── contract/
    ├── test_corpus_self_consistency.py         # extended: parametrize over "c" too
    └── test_c_dangerous_function_discipline.py # new — mirrors 002's and 003's discipline tests,
                                                # scoped to C's 4-class by-name set, and asserting
                                                # CWE-078 is in it while CWE-476/094 are not
```

**Structure Decision**: Extends the existing single-project layout (Option 1) with no new top-level
directories. `corpus/c/` follows the exact `cwe-<id>-<slug>/` pattern every other language already
uses — a sixth language is data content plus one CLI choices-list entry, not new architecture,
reconfirming for the third time the premise `002` established.

## Complexity Tracking

> No Constitution Check violations were identified; this table is not applicable.
