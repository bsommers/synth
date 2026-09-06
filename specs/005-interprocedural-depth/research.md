# Phase 0 Research: Inter-procedural and Cross-File Corpus Depth

Resolves every Technical Context unknown for `plan.md` and records the reasoning behind each design
decision. Section numbers are referenced from `plan.md`, `data-model.md`, and `tasks.md`.

This is the first feature since `001` to change `tools/generate_gold.py`'s *logic* rather than only
its `--language` choices list. Features `002`, `003`, and `004` each added a language; this one adds
a **dimension**. §9 records the test-first posture that follows from that.

---

## 1. How a depth sample's gold finding is expressed (the central decision)

**Decision**: one gold finding per depth sample, a **single location at the sink**, in exactly the
same SARIF shape as every existing finding. No change to `evaluate_scanner.py`. No `codeFlows`.

**Rationale**: the question looks like it needs path-aware ground truth, and it does not. The
measurement objective is *"does this scanner follow data across a boundary?"* — and a scanner that
does not simply **fails to report the sink at all**, taking a false negative the existing comparator
already scores correctly. The discriminating signal is the miss, not the path.

This is worth stating plainly because it is what keeps the feature small: recording paths would
require a richer gold format, a matching algorithm that compares flows, and a partial-credit scoring
policy — three changes to the scoring engine, all of which land squarely inside Principle IV's
non-negotiable test-first scope, to measure something the false negative already tells us.

**The constitution anticipated this.** Principle V says extensions such as inter-procedural
taint-flow diffing via `codeFlows`/`threadFlows` "MUST be additive: they may award partial credit or
richer scoring, but MUST NOT change the baseline sink-proximity TP/FP/FN result when the extension is
disabled." A sink-located finding *is* the baseline sink-proximity result. This design leaves that
baseline untouched and leaves room for the deferred partial-credit work to be layered on later
without invalidating any benchmark produced in the meantime.

**Consequence, stated honestly**: this corpus measures whether a scanner reaches the right
conclusion, not how much of the path it reconstructed. A tool that finds the sink by luck — say, by
flagging every `execute()` call regardless of reachability — scores the same as one that genuinely
traced the flow. That is a real limitation, and it is exactly what the deferred `codeFlows` item
exists to address. It is mitigated here by the Path-Sanitized Negative Samples (§6), which penalize
precisely that lucky-guess behavior: the sink is present and reached, but sanitized, so a
flag-every-sink scanner takes a false positive.

**Alternatives considered**:
- *Gold finding with full `codeFlows`.* Rejected for this feature — see above. Deferred, not
  discarded.
- *One gold finding per file in a multi-file sample (source and sink both).* Rejected: it would make
  a scanner that reports only the sink take a false negative for the source file, penalizing correct
  behavior. The vulnerability is at the sink; the source is context.

---

## 2. Pilot language: Python

**Decision**: Python is the single pilot language for this feature. The other five follow in later
features, one at a time (FR-011).

**Rationale**:
- **Cross-file mechanics are trivial**, so the sample exercises the *scanner's* analysis rather than
  unusual language ceremony — a plain `from helpers import build_query` and nothing else.
- **Dynamic typing makes it the harder case, not the easier one.** A scanner cannot lean on static
  types or a linker to resolve the call target across modules; it has to actually do the work. That
  makes Python a *sharper* discriminator for cross-file capability than a statically-typed language
  would be, which is the opposite of the intuitive assumption and the main reason to start here.
- **Smallest existing corpus** (17 classes, 54 sample files), so the added samples are proportionally
  most visible and the total stays readable (SC-008).
- Python is the most likely first target for a new taint-tracking tool, so the samples get exercised
  against a real scanner soonest (SC-003/SC-004 are far more meaningful measured against a real tool
  than against a fixture).

**Alternatives considered**: *Java* — the classic enterprise SAST target, but its cross-file samples
carry package/classpath ceremony that dilutes what is being measured. *C* — cross-file matters most
there in practice, but `#include` semantics make "cross-file" ambiguous (a header include is
textually single-file after preprocessing), which would muddy the ground truth. Both are better
handled once the contract is proven.

---

## 3. Variant-count contract: no change needed (revised)

**Decision**: **leave the variant-count contract entirely alone.** `needs_3rd_variant` stays a
boolean, and `generate_gold.py`'s exact-equality check stays exact. Depth samples are collected as a
**separate category** from vulnerable variants and never counted against that check.

**This reverses an earlier draft of this section**, which proposed changing the column to
`min_vulnerable_variants` (integer) and relaxing `==` to `>=`. That draft rested on the premise that
"the corpus's depth is structurally frozen — a class cannot gain a variant at all." The premise was
tested and found false.

**The evidence**: a `vuln_interproc_1.py` file was copied into
`corpus/python/cwe-089-sql-injection/` and generation re-run. Result: `classes_found: 17`,
`findings_written: 37`, and a **byte-identical** `gold.sarif.json` (md5 unchanged at
`45930dfe…`). No error was raised. The reason is mechanical — the count check operates on files
matched by `^vuln_variant_(\d+)\.\w+$`, and a file named `vuln_interproc_1.py` does not match it, so
it is never collected as a variant and never counted.

**Why leaving it alone is also the better design, not merely the cheaper one**:

- A "variant" means *another way of writing the same single-function shape*. A depth sample is not
  another way of writing that shape; it is a different shape on a different axis. Folding the two
  into one counter would conflate breadth with depth in the one number a reviewer uses to judge
  per-class coverage.
- The relaxation solved a problem this feature does not have. Its only real benefit was permitting a
  4th `vuln_variant` — and SC-008 plus this feature's entire premise say we explicitly do **not**
  want more same-shape variants. Building a mechanism to enable something we have decided against is
  the definition of speculative scope.
- It removes the only change that would have touched all six language corpora simultaneously, which
  was the feature's single largest regression risk and the reason it needed a hash-pin plus a
  dedicated six-language verification checkpoint.

**Consequence**: the generator still changes — it must learn to *collect* the new shapes (§4) — but
the existing validation path is untouched, `_load_needs_3rd_variant()` keeps its name and its
boolean column, and no pre-existing class's requirement moves. SC-006's byte-identical guarantee for
the five non-pilot languages is now nearly trivial to satisfy, and is kept as a cheap regression net
rather than as the load-bearing safety mechanism it would otherwise have been.

**Alternatives considered**: *Count depth samples toward the variant minimum anyway, for a single
unified per-class number.* Rejected for the first bullet above — one number covering two different
axes is less informative than two, not more.

---

## 4. Multi-file sample layout

**Decision**: a cross-file sample is a **subdirectory inside a class directory**, containing the
files that together form one logical vulnerability:

```text
corpus/python/cwe-089-sql-injection/
├── vuln_variant_1.py            # existing: single self-contained function
├── vuln_variant_2.py            # existing
├── vuln_variant_3.py            # existing
├── vuln_interproc_1.py          # new: one file, source and sink in different functions
├── negative_1.py                # existing
├── negative_interproc_1.py      # new: Path-Sanitized Negative
└── vuln_crossfile_1/            # new: one logical sample, several files
    ├── handler.py               #   untrusted source enters here, calls into the sink module
    └── database.py              #   sink lives here — the GOLD marker goes in this file
```

**Rationale**: this was verified to be additive before being chosen. `generate_gold.py` collects
samples by matching *filenames* against `vuln_variant_(\d+)\.\w+` / `negative_(\d+)\.\w+`, so a
subdirectory inside a class directory is currently ignored rather than erroring — confirmed
empirically by creating a probe subdirectory under `corpus/python/cwe-089-sql-injection/` and
re-running generation, which produced the same 17 classes and 37 findings. The generator must
therefore be *taught* to walk these directories; nothing has to be un-taught.

**Naming carries the shape** (FR-010/SC-002): `vuln_variant_*` = single self-contained function (the
corpus's existing shape, unchanged), `vuln_interproc_*` = one file with at least one intervening
function, `vuln_crossfile_*/` = multiple files. A reviewer reads the shape off the filename without
consulting the taxonomy. The alternative — reusing `vuln_variant_N` for every shape and recording
depth only in `TAXONOMY.md` — was rejected because it puts the sample's most important property
outside the sample, which FR-010 forbids.

**Marker placement**: exactly one `GOLD:` marker across the whole group, in the file containing the
sink, on the line above it — identical to the existing rule, applied at group scope rather than file
scope. Every other file in the group carries no marker, exactly like a negative sample.

---

## 5. Which classes get depth samples (FR-006)

**Decision**: only **flow-bearing** classes — those whose flaw is an untrusted source reaching a
dangerous sink. For Python's 17 classes:

| Flow-bearing (9) | Not flow-bearing (8) | Why not |
|---|---|---|
| CWE-079, 089, 078, 020, 022, 434, 502, 918, 094 | CWE-352, 862, 287, 306, 863 | the flaw is a **missing check**; there is no source-to-sink path to lengthen |
| | CWE-798, 276 | the flaw is a **hardcoded constant** (a credential, a permission mode); no untrusted input is involved at all |
| | CWE-269 | the flaw is **operation ordering**, not data movement |

**Rationale**: lengthening the call chain only adds discriminating power when there is a *flow* to
follow. Wrapping a missing-authorization check in three extra functions does not test dataflow
analysis; it tests nothing, and costs a reviewer the same reading time as a sample that does. This is
the same subsumption instinct that kept CWE-119 out of the C corpus: added mass is not added signal.

CWE-798 is the clearest case — a hardcoded credential has no untrusted source by definition, so an
"inter-procedural hardcoded credential" is a contradiction. CWE-434 is the borderline call and is
included: the uploaded filename genuinely flows from an untrusted source to a filesystem sink, and
the missing extension check sits on that path.

---

## 6. Path-Sanitized Negative Samples (FR-007)

**Decision**: each class receiving depth samples also receives one negative sample in which the flow
**genuinely crosses the same boundary** but passes through a sanitizer on the way to the sink.

**Rationale**: this is the same discipline features `002`/`003`/`004` each applied to their own axis,
and it is what makes this feature's measurement honest given §1's sink-only design. The cheap
heuristic for this axis is *"any untrusted value that reaches a sink is a finding"* — and without a
path-sanitized negative, a scanner that simply flags every sink would score perfectly on every depth
sample without doing any analysis at all, which would defeat the entire purpose of adding them.

**The flow must remain present.** A negative sample that *removes* the flow instead of sanitizing it
does not exercise the axis — it degenerates into an ordinary negative. This mirrors `004`'s rule that
a Dangerous-Function Negative must still contain its flagged call, and it is asserted by a contract
test rather than left to review.

**The sanitizer must be non-local** (FR-007a). This is a tightening over an earlier draft, which
required only that the sanitizer be somewhere "on the path" — including, implicitly, inside the
sink's own function. That would have left a real hole: a scanner doing purely *local* pattern
matching ("a sink, with no known sanitizer call nearby") avoids the false positive without performing
any cross-boundary reasoning at all. This is not a hypothetical scanner — sanitizer-aware local
matching is exactly what Semgrep's taint mode and comparable rule engines implement.

Placing the sanitizer in a **different function** from the sink closes the hole: to avoid the false
positive, a scanner must connect the sanitizing call in one function to the sink in another, which
is the very capability this feature exists to measure. The cost is zero — same file count, same
sample count, just a stricter authoring rule with a contract test asserting it.

---

## 7. Scope: how many samples, and why not more

**Decision** for the Python pilot:

| Shape | Classes | Files |
|---|---|---|
| Inter-procedural vulnerable | all 9 flow-bearing | 9 |
| Cross-file vulnerable | 4 of them (CWE-079, 089, 078, 022) | 8 (2 each) |
| Path-Sanitized Negative | all 9 flow-bearing | 9 |
| **Total new** | | **26** |

Python goes from 54 to 80 sample files (+48%) and from 37 to 50 gold findings.

**Rationale**: this is deliberately *not* "every class gets every shape." The cross-file subset is
the four classes where a real application most naturally splits source from sink across modules — a
request handler in one module calling a query/shell/template/filesystem helper in another. That is a
substantive criterion, not a quota: cross-file capability is a single scanner property, and testing
it across four varied sink types measures it as well as nine would while costing a reviewer less than
half the reading.

SC-008's "no more than roughly half again" is the guard rail that keeps this honest, and +48% sits
just inside it. The whole feature exists because discrimination per sample beats sample count; a
scope that quietly maximized count would contradict its own premise.

---

## 8. Measurement: per-shape recall, real scanners, and a published limit

### 8a. Per-shape recall replaces an aggregate figure

**Decision**: recall is reported **separately per depth shape** (single-function, inter-procedural,
cross-file), via a small dedicated CLI tool, and SC-003 is validated against real off-the-shelf
scanners already benchmarked in `docs/SCANNER_COMPARISON.md` — not only against purpose-built
fixtures.

**Rationale**: an earlier draft claimed SC-003 as "aggregate recall drops measurably." That claim is
confounded, and the repository's own published numbers show why: Semgrep scores **0.081 recall** and
Bandit **0.189** on the existing 37 Python findings. A scanner already missing 92% of findings will
move only slightly in aggregate when 13 more findings it also misses are added, and nothing about
that movement attributes the miss to *analysis depth* rather than to the class coverage gaps it
already had.

Holding the scanner and the class set fixed and varying only the depth shape gives a clean signal:
if Semgrep finds N of the single-function samples in CWE-089/078/079/022 but 0 of the
inter-procedural and cross-file samples in **those same classes**, the difference is attributable to
depth alone. That is a far stronger claim than an aggregate delta, and it is the number a scanner
author would actually want.

**Tooling**: a new `tools/recall_by_shape.py` computes it by partitioning gold findings on their file
path (`vuln_variant_*` / `vuln_interproc_*` / `vuln_crossfile_*/`). It is a separate tool, not an
addition to `evaluate_scanner.py`, so the baseline comparator stays untouched (§1). Because it does
compute a metric, Principle IV's test-first rule applies to it and is honored.

### 8b. Fixtures

Four fixtures model the scanner archetypes being measured. Each is a static SARIF file, consistent
with how `002`/`003`/`004` modeled their naive scanners:

| Fixture | Models | Proves |
|---|---|---|
| `python_single_function_scanner.sarif.json` | finds sinks only within one function | SC-003: zero recall on both depth shapes |
| `python_single_file_scanner.sarif.json` | analyzes each file in isolation | SC-004: a false negative for every cross-file sample |
| `python_flow_over_flagging_scanner.sarif.json` | follows flows but ignores sanitizers | SC-005: false positives attributable to Path-Sanitized Negatives |
| `python_sink_only_scanner.sarif.json` | reports every sink, follows nothing | SC-009: publishes this design's limit as a number |

### 8c. Publishing the limit (SC-009)

**Decision**: the fourth fixture's measured score is recorded in `docs/SCANNER_COMPARISON.md`, so
what this corpus can and cannot distinguish is a published number rather than a caveat in prose.

**What it will show, and why it is worth publishing**: a scanner that flags every sink and follows
nothing achieves **full recall** — every gold finding is located at a sink, so it finds all of them,
including the cross-file ones it did no work to reach. It is separated from a genuine taint-tracking
scanner **only by precision**, through the false positives it takes on the Path-Sanitized Negative
Samples.

That is the honest statement of §1's sink-only design: *this corpus distinguishes real flow analysis
from sink-flagging by precision, not by recall.* Stating it as a measured number is more useful than
burying it in a limitations paragraph, and it makes clear exactly what the deferred `codeFlows`
partial-credit work would add — the ability to separate them by recall too, by crediting a scanner
for reconstructing the path rather than only for landing on its endpoint.

---

## 9. Test-first posture (Principle IV)

**Decision**: apply red-green-refactor to the generator's new collection logic (§4) and to
`tools/recall_by_shape.py` (§8a).

**Rationale**: Principle IV is non-negotiable for code affecting TP/FP/FN classification, tolerance
matching, or metric computation. Two pieces of this feature engage it, for different reasons:

- **`recall_by_shape.py` computes a metric outright**, so the principle applies directly and without
  argument.
- **The generator's collection logic** is a corpus-integrity concern rather than a classifier —
  `evaluate_scanner.py` is untouched, so the letter of the principle is arguably not triggered. But
  what the generator collects determines what lands in the gold file, and the gold file *is* ground
  truth under Principle I. The gap between "not strictly scoring logic" and "determines ground truth"
  is too small to lean on, and the tests cost almost nothing.

Concretely, written before the implementation and failing against current behavior:
- a `vuln_interproc_N` file is collected and yields a finding (fails today: not collected at all);
- a cross-file group yields **exactly one** finding, located in the sink file;
- a cross-file group with a marker in more than one file is rejected;
- a negative group carrying any marker is rejected;
- a one-file `vuln_crossfile_N/` group is rejected (it is not cross-file);
- per-shape recall partitions findings correctly across the three shapes;
- all six pre-existing gold files are **byte-identical** afterward (SC-006).

**Scope note**: this list is materially shorter than an earlier draft's, which also had to cover the
variant-count relaxation across all six languages. That change was dropped (§3), taking with it the
feature's largest regression surface. SC-006's pin is retained as a cheap net, but it is no longer
load-bearing — the five non-pilot corpora are now untouched by construction rather than by
verification.
