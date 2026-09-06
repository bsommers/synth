# Implementation Plan: Inter-procedural and Cross-File Corpus Depth

**Branch**: `005-interprocedural-depth` | **Date**: 2026-09-06 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/005-interprocedural-depth/spec.md`

## Summary

Close the corpus's most significant blind spot: every sample today is a single self-contained
function, so a scanner needs no dataflow analysis whatsoever to score perfectly on the vulnerable
variants. The corpus currently cannot distinguish a serious taint engine from a well-tuned grep.

This feature adds two harder sample shapes — **inter-procedural** (source and sink in different
functions of one file) and **cross-file** (source and sink in different files) — for a single pilot
language, Python. Three decisions carry it:

1. **A depth sample's gold finding is a single location at the sink** (research.md §1). This looks
   like it needs path-aware ground truth and does not: a scanner that cannot follow the flow simply
   fails to report the sink and takes a false negative, which the existing comparator already scores
   correctly. The discriminating signal is the miss, not the path. This keeps `evaluate_scanner.py`
   completely untouched and is exactly what constitution Principle V requires of flow-aware work —
   the baseline sink-proximity result must stay stable so deferred `codeFlows` partial-credit scoring
   can be layered on later without invalidating benchmarks produced in the meantime.

2. **No contract change is needed** (research.md §3). An earlier draft proposed relaxing the
   generator's exact variant-count check to a floor, on the premise that the corpus's depth was
   structurally frozen. That premise was tested and found false: a `vuln_interproc_1.py` file dropped
   into a class directory produced byte-identical gold output, because the count operates only on
   files matching `vuln_variant_<N>`. Depth samples are therefore collected as a **separate
   category** and never counted as variants — which is also the better model, since a variant is
   another way of writing the same shape while a depth sample is a different shape entirely.
   Dropping it removed the only change that would have touched all six corpora at once.

3. **Depth applies only to flow-bearing classes** (research.md §5). Lengthening a call chain only
   adds discriminating power when there is a flow to follow; wrapping a missing-authorization check
   in three extra functions tests nothing while costing the same reading time. Nine of Python's
   seventeen classes qualify; the other eight are excluded with a recorded reason — the same
   "added mass is not added signal" instinct that kept CWE-119 out of the C corpus.

Scope is deliberately restrained: 26 new files, Python from 54 to 80 samples (+48%). The feature
exists because discrimination per sample beats sample count, so a scope that quietly maximized count
would contradict its own premise. SC-008 is the guard rail.

## Technical Context

**Language/Version**: Python 3.11 for tooling (unchanged). Python is also the pilot corpus language —
chosen because its trivial import mechanics keep cross-file samples about the *scanner's* analysis
rather than language ceremony, and because dynamic typing makes cross-file resolution **harder**, not
easier: a scanner cannot lean on static types or a linker to resolve the call target, so Python is a
sharper discriminator than a statically-typed pilot would be (research.md §2).

**Primary Dependencies**: None beyond the Python standard library. No new dependency, no build system.

**Storage**: N/A — plain text/JSON committed to the repository, unchanged.

**Testing**: `pytest`. This is the first feature since `001` to change generator *logic*, so unlike
`002`/`003`/`004` it carries real test work: unit tests for collecting the two new sample shapes
(including the rejection cases — two markers in one group, a marker in a negative group, a one-file
"cross-file" group), unit tests for `tools/recall_by_shape.py`'s partitioning, a contract test for
Path-Sanitized Negative discipline covering both the flow-still-present and sanitizer-is-non-local
rules, and a regression pin asserting all six pre-existing gold files are byte-identical. Written
test-first (research.md §9).

**Target Platform**: Linux CI runner with Python 3.11 — unchanged.

**Project Type**: Single project — corpus data plus the existing CLI toolset, extended in place.

**Performance Goals**: Not performance-sensitive, unchanged.

**Constraints**:

- **`evaluate_scanner.py` MUST NOT be modified.** The whole design rests on the baseline scoring path
  being untouched (research.md §1; Principle V). If this feature finds itself editing the comparator,
  the sink-only decision has been abandoned and the plan needs revisiting, not patching.
- **All six pre-existing gold files MUST remain byte-identical** (SC-006). Now satisfied largely by
  construction rather than by verification, since no existing rule changes; the pin is retained as a
  cheap net.
- **Path-Sanitized Negatives MUST place the sanitizer in a different function from the sink**
  (FR-007a). A sanitizer adjacent to the sink is defeatable by local pattern matching — which real
  rule engines with sanitizer support already do — so an adjacent one would let a scanner dodge the
  false positive without any cross-boundary reasoning, hollowing out the sample's entire purpose.
- Each cross-file group has **exactly one** source-to-sink path, so its single gold finding is
  unambiguous (FR-012).
- No real credentials, real production code, or actually-exploitable targets — unchanged.

**Scale/Scope**: Per research.md §7 — 9 inter-procedural vulnerable samples (all flow-bearing
classes), 4 cross-file groups (8 files, for CWE-079/089/078/022), 9 Path-Sanitized Negatives. 26 new
files; Python 54 → 80 samples, 37 → 50 gold findings.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | Gold remains generated solely from in-source markers. The one-marker-per-sample rule is preserved and extended to group scope: a cross-file group carries exactly one marker and yields exactly one finding, so ground truth stays unambiguous and no sample can produce two competing findings for one sink. | PASS |
| II. Deterministic, Reproducible Comparison | Multi-file group walking uses `sorted()` traversal like the existing collectors, so output is independent of filesystem ordering. Determinism is verified by the existing two-run byte-identical check (quickstart step 2), and SC-006 additionally pins all six pre-existing gold files. | PASS |
| III. CLI-First, Pipeline-Native | No CLI surface change at all — no new flag, no new argument, no new language. Behavior changes are confined to what the existing `--language` invocation accepts as a valid corpus. | PASS |
| IV. Test-First for Scoring Logic (NON-NEGOTIABLE) | `evaluate_scanner.py` is untouched, so baseline TP/FP/FN classification and tolerance matching are unchanged. Two things still engage this principle and are handled test-first (research.md §9): `tools/recall_by_shape.py` computes a metric, so it applies directly and without argument; and the generator's collection logic determines what lands in the gold file, which *is* ground truth under Principle I — a gap too small to lean on. | PASS |
| V. Standards-Compliant, Explicit Extension | This principle explicitly anticipates inter-procedural taint-flow work and requires it to be additive — never changing the baseline sink-proximity TP/FP/FN result when the extension is disabled. This design satisfies that in the strongest available way: it does not merely preserve the baseline, it *is* the baseline, deferring `codeFlows` scoring entirely. Findings remain spec-valid SARIF v2.1.0 of unchanged shape. | PASS |
| Data & Artifact Standards | All new samples synthetic, no real secrets or exploitable targets — unchanged standard, and depth samples introduce no new risk category (they are the same sinks, reached over a longer path). | PASS |
| Corpus Scope & Language Rollout | All six languages already at full coverage before this feature begins. The rule is honored at the new dimension too: depth ships for one pilot language and reaches full coverage there before any other language starts (FR-011), exactly as each language corpus was rolled out one at a time. | PASS |
| Development Workflow & Quality Gates | No CLI-argument-shape, output-JSON-shape, or exit-code change to any existing tool. `tools/recall_by_shape.py` is a new, separate CLI following the existing conventions (JSON on stdout, non-zero exit with stderr on error). The layout addition is documented in `contracts/corpus-layout-depth-addendum.md` and changes no existing rule. | PASS |

No violations identified. Complexity Tracking table is not applicable.

**Post-Phase 1 re-check**: after the revisions recorded in research.md §3, every model change in
`data-model.md` is **additive** — the earlier draft's non-additive column change
(`needs_3rd_variant` → `min_vulnerable_variants`) was dropped once testing showed depth samples never
interact with that check. What remains: a new `Multi-File Sample Group` entity that produces output
indistinguishable in form from any existing finding, a new `Sample.depth_shape` value set whose
default describes every pre-existing sample, a new `negative_subtype` value, and a new
`is_flow_bearing` column. The last is deliberately **language-independent**, unlike
`002`/`003`/`004`'s three boundary flags — whether a weakness consists of a data flow is a property
of the weakness, not of a language's expression of it, so one column is recorded rather than six that
would always agree. Gate still PASSES, with a smaller change surface than at the Phase 0 check.

## Project Structure

### Documentation (this feature)

```text
specs/005-interprocedural-depth/
├── plan.md                                       # This file
├── research.md                                   # Phase 0 output
├── data-model.md                                 # Phase 1 output
├── quickstart.md                                 # Phase 1 output
├── contracts/
│   └── corpus-layout-depth-addendum.md           # Phase 1 output — layout + marker + CLI changes
├── checklists/
│   └── requirements.md                           # /speckit-specify output
└── tasks.md                                      # Phase 2 output (/speckit-tasks)
```

### Source Code (repository root)

```text
corpus/
├── TAXONOMY.md            # extended only: new is_flow_bearing column with a recorded reason on
│                          # every `false` row, plus Python pilot depth coverage per class.
│                          # needs_3rd_variant and every existing per-class value are UNCHANGED.
├── STATUS.md              # extended: gains a depth-rollout line for python
└── python/
    └── cwe-<id>-<slug>/
        ├── vuln_variant_N.py           # unchanged
        ├── vuln_interproc_N.py         # new: source and sink in different functions
        ├── vuln_crossfile_N/           # new: a directory — one logical sample, 2+ files
        │   ├── handler.py              #   untrusted source
        │   └── database.py             #   sink; carries the GOLD marker
        ├── negative_N.py               # unchanged
        └── negative_interproc_N.py     # new: Path-Sanitized Negative

tools/
├── generate_gold.py      # modified (first logic change since 001), collection only:
│                         #   - collect vuln_interproc_* / negative_interproc_* files as a
│                         #     SEPARATE category, not counted as variants
│                         #   - walk vuln_crossfile_*/ and negative_crossfile_*/ groups,
│                         #     enforcing exactly one marker per group, finding at the sink
│                         #   - variant-count check and _load_needs_3rd_variant: UNCHANGED
├── recall_by_shape.py    # new: reports recall partitioned by depth shape (SC-003), a separate
│                         #   tool so the baseline comparator stays untouched
└── evaluate_scanner.py   # UNTOUCHED — see Constraints

tests/
├── unit/
│   ├── test_generate_gold.py                  # extended: new-shape collection, group walking,
│   │                                          # multi-marker/one-file/negative-marker rejections
│   └── test_recall_by_shape.py                # new: shape partitioning and recall math
├── contract/
│   ├── test_corpus_self_consistency.py        # unchanged in shape; python's expected count grows
│   ├── test_gold_files_unchanged.py           # new: SC-006 regression pin for all six languages
│   └── test_python_path_sanitized_discipline.py  # new: flow-still-present AND sanitizer-non-local
└── fixtures/
    ├── python_single_function_scanner.sarif.json      # new (SC-003)
    ├── python_single_file_scanner.sarif.json          # new (SC-004)
    ├── python_flow_over_flagging_scanner.sarif.json   # new (SC-005)
    └── python_sink_only_scanner.sarif.json            # new (SC-009: publishes the design's limit)
```

**Structure Decision**: No new top-level directories. The multi-file group is a subdirectory *inside*
an existing class directory, which was verified additive before being chosen — the generator matches
sample filenames by pattern, so a subdirectory is currently ignored rather than an error (confirmed
empirically against `corpus/python/cwe-089-sql-injection/`). The generator must be taught to walk
these groups; nothing has to be un-taught, which is what keeps SC-006 achievable.

## Complexity Tracking

> No Constitution Check violations were identified; this table is not applicable.
