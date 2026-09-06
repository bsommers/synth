# Feature Specification: Inter-procedural and Cross-File Corpus Depth

**Feature Branch**: `005-interprocedural-depth`

**Created**: 2026-09-06

**Status**: Draft

**Input**: User description: "Add depth-of-difficulty samples to the corpus: inter-procedural
(cross-function, same-file) and cross-file vulnerability samples, where the tainted source and the
vulnerable sink are separated by at least one function boundary or file boundary. Today every sample
in the corpus is a single self-contained function in a single file, and the per-class variant count
is hard-capped at exactly 2 (3 for CWE-079/089/078) by an equality check in
tools/generate_gold.py, so a class cannot gain additional variants at all without a contract change.
This feature raises that cap and introduces the harder sample shapes. The motivation is
discrimination, not volume: ten cross-file samples separate scanners that do real taint tracking
from ones that only pattern-match a sink far better than a hundred near-duplicate single-function
variants, and bulk volume would also trade away the corpus's stated virtue of being a ground truth
small enough to read end to end. Explicitly IN scope: changing corpus/TAXONOMY.md's
needs_3rd_variant boolean into a per-class variant count; relaxing generate_gold.py's exact-equality
variant check to a minimum; a new multi-file sample layout so one logical vulnerability can span
several files; and authoring the new samples for one pilot language first, following the
constitution's one-at-a-time rollout discipline, before rolling out to the other five. Explicitly
OUT of scope and still deferred: SARIF codeFlows-based partial-credit scoring of taint paths, which
remains the existing roadmap item. Resolve as a central design question how a multi-file sample's
gold finding is expressed given that the harness matches on (ruleId, uri, startLine)."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Inter-procedural Samples Separate Real Analysis from Sink Pattern-Matching (Priority: P1) 🎯 MVP

A scanner-evaluation user needs samples where the tainted input enters at one function and reaches
the dangerous sink in a *different* function within the same file, so that a scanner which only
pattern-matches the sink line — the dominant cheap heuristic measured across features `002`, `003`,
and `004` — can be told apart from one that actually follows data between functions.

**Why this priority**: Every sample in the corpus today is a single self-contained function, which
means a scanner needs no dataflow analysis whatsoever to score perfectly on the vulnerable variants.
This is the corpus's most significant blind spot: it currently cannot distinguish a serious taint
engine from a well-tuned grep. Inter-procedural samples close that gap with the smallest possible
change — they remain single files, so they need no new layout, and they are immediately scoreable by
the existing harness.

**Independent Test**: Can be fully tested by generating the pilot language's corpus with the
inter-procedural samples present, running the evaluation harness with the gold file as both inputs,
and confirming a perfect score — and separately by confirming a sink-only scanner fixture scores
measurably worse on these samples than on the existing single-function ones.

**Acceptance Scenarios**:

1. **Given** an inter-procedural vulnerable sample where a tainted value passes through at least one
   intermediate function before reaching the sink, **When** the corpus is generated, **Then** exactly
   one gold-standard finding exists for it, located at the sink.
2. **Given** the pilot language's corpus including inter-procedural samples, **When** the evaluation
   harness is run using the gold file as both inputs, **Then** it reports 100% precision and recall
   with no false positives or false negatives.
3. **Given** a vulnerability class whose flaw is a missing check or a constant value rather than a
   flow from an untrusted source to a sink (for example hardcoded credentials, or a missing
   authorization check), **When** depth samples are considered for it, **Then** it is excluded with a
   recorded reason — there is no source-to-sink path to lengthen, and manufacturing one would produce
   an unnatural sample.

---

### User Story 2 - Cross-File Samples Raise the Bar to Whole-Program Analysis (Priority: P2)

A scanner-evaluation user needs samples where the tainted source and the vulnerable sink live in
*different files*, so that scanners limited to single-file analysis — a very common real-world
limitation — are distinguished from those that resolve calls across module boundaries.

**Why this priority**: This is the strictly harder case and the one that most sharply discriminates
between tools, but it depends on a new multi-file sample layout that does not exist yet, so it is
sequenced after User Story 1's simpler same-file shape has proven the variant-count contract change.

**Why this priority is safe to defer**: User Story 1 already delivers a usable improvement over
today's corpus; a scanner can be meaningfully benchmarked on inter-procedural depth without any
cross-file samples existing.

**Independent Test**: Can be fully tested by generating just the cross-file samples, confirming each
produces exactly one gold-standard finding at its sink, and confirming a single-file-only scanner
fixture records a false negative for each — independent of whether User Story 1's samples exist.

**Acceptance Scenarios**:

1. **Given** a cross-file vulnerable sample whose untrusted source is in one file and whose sink is
   in another, **When** the corpus is generated, **Then** exactly one gold-standard finding exists,
   located at the sink in the file containing it, and no finding is recorded for the source file.
2. **Given** a cross-file sample, **When** a scanner that analyzes each file in isolation is
   evaluated against the corpus, **Then** the harness records a false negative for that sample —
   confirming cross-file capability is actually being measured.
3. **Given** the corpus's existing single-file samples, **When** the multi-file layout is introduced,
   **Then** every pre-existing sample and every pre-existing language's gold file is unchanged —
   the new layout is additive and does not alter any established corpus content.

---

### User Story 3 - Path-Sanitized Negatives Prevent Rewarding Naive Flow-Flagging (Priority: P3)

A scanner-evaluation user needs to know whether a scanner that follows data across boundaries also
recognizes *sanitization applied along the path* — so that a tool whose heuristic is "any untrusted
value that reaches a sink is a finding" is not rewarded as if it reasoned correctly.

**Why this priority**: This applies the corpus's established false-positive discipline to the new
axis. Features `002`, `003`, and `004` each proved that a scanner must not score well on a cheap
syntactic heuristic; the analogous cheap heuristic here is "flag any cross-boundary flow into a
sink," and the corresponding negative sample is one where the flow genuinely exists but is
neutralized by a sanitizer in an intermediate function. It is sequenced last because it needs User
Stories 1 and 2's shapes to exist before there is anything to hold a false-positive check against.

**Independent Test**: Can be fully tested by running a scanner (or a fixture) that flags every
cross-boundary flow against just this story's negative samples, and confirming a measurably non-zero
false-positive count attributable specifically to them.

**Acceptance Scenarios**:

1. **Given** a sample where an untrusted value crosses a function or file boundary but passes through
   a sanitizing transformation before reaching the sink, **When** the corpus is generated, **Then**
   no gold-standard finding exists for it.
2. **Given** those path-sanitized negative samples, **When** a scanner that flags every
   source-reaches-sink flow regardless of intervening sanitization is evaluated, **Then** the harness
   reports a measurably non-zero false-positive count specifically attributable to them.
3. **Given** a path-sanitized negative sample, **When** it is authored, **Then** the flow itself
   remains present and genuinely crosses the boundary — a sample that simply removes the flow would
   not exercise this axis at all, in the same way that a Dangerous-Function Negative Sample must
   still contain its flagged call.

---

### Edge Cases

- What happens when a vulnerability class has no untrusted-source-to-sink flow at all? It is excluded
  from depth samples with a recorded reason (User Story 1, Acceptance Scenario 3). Depth applies only
  to classes whose flaw is a flow; for classes whose flaw is a missing check, an absent guard, or a
  hardcoded constant, an artificially lengthened call chain would add reading burden without adding
  discriminating power.
- What happens to the corpus's stated virtue of being "small enough to read end to end" as depth
  samples are added? This feature deliberately optimizes for discrimination per sample rather than
  sample count: a small number of genuinely harder samples is preferred over bulk near-duplicate
  variants, and the per-class minimum is a floor that permits additional variants rather than a quota
  that demands them.
- What happens when the sink in a multi-file sample is reachable by more than one path through the
  files? The sample is authored to have exactly one source-to-sink path, so its single gold finding
  is unambiguous — multi-path flows would make the ground truth's meaning depend on which path a
  scanner happened to follow.
- What happens if a scanner reports the *source* location rather than the sink for a cross-file
  flow? Under this feature's gold contract that counts as a miss at the sink, which is the recorded
  ground truth. Crediting alternative in-path locations is precisely the partial-credit scoring
  question that remains deferred, and is explicitly out of scope here.
- What happens to the existing per-class variant counts when depth samples are added? Nothing. Depth
  samples are a distinct category, counted separately from vulnerable variants (FR-003), so every
  class's existing variant requirement and its validation are untouched. No relaxation of the
  existing count rule is needed for this feature.
- What happens if a scanner reports every sink without following any flow at all? It achieves full
  recall, because every gold finding is located at a sink. It is separated from a genuine
  taint-tracking scanner only by the false positives it takes on the Path-Sanitized Negative Samples
  — which is why FR-007a requires those sanitizers to be non-local, and why SC-009 requires that
  scanner's measured score to be published rather than merely acknowledged.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The corpus MUST support vulnerable samples in which the untrusted source and the
  vulnerable sink are separated by at least one function boundary within a single file
  (inter-procedural samples).
- **FR-002**: The corpus MUST support vulnerable samples in which the untrusted source and the
  vulnerable sink are located in different files, with the two files related as a single logical
  sample (cross-file samples).
- **FR-003**: Depth samples MUST form a sample category **distinct from** the existing vulnerable
  variants, collected and counted separately, so that adding them neither alters any class's
  established variant-count requirement nor requires relaxing the corpus's existing validation of it.
- **FR-004**: Adding depth samples to a class MUST NOT change that class's existing vulnerable
  variants, negative samples, or any of their gold-standard findings.
- **FR-005**: Each depth sample MUST have exactly one corresponding gold-standard finding, located at
  its sink, recorded in the same SARIF v2.1.0 form and matched on the same fields as every existing
  finding — no change to how the evaluation harness matches findings.
- **FR-006**: Depth samples MUST be applied only to vulnerability classes whose flaw is an untrusted
  source reaching a dangerous sink. Classes whose flaw is a missing check, an absent guard, or a
  hardcoded constant MUST be excluded, with the exclusion reason recorded per class.
- **FR-007**: For each class receiving depth samples, the corpus MUST also include at least one
  negative sample in which the flow genuinely crosses the same boundary but is neutralized by a
  sanitizing transformation along the path — so a scanner cannot score well merely by flagging every
  cross-boundary flow into a sink. The flow MUST remain present in such a sample; removing the flow
  instead of sanitizing it does not satisfy this requirement.
- **FR-007a**: In such a negative sample, the sanitizing transformation MUST be applied in a
  different function (or file) from the sink, never adjacent to it. A sanitizer sitting in the sink's
  own function can be recognized by purely local pattern matching, which would let a scanner avoid
  the false positive without performing any cross-boundary reasoning — defeating the purpose of the
  sample.
- **FR-008**: Introducing the multi-file layout MUST NOT alter any existing sample, any existing
  per-language gold-standard file, or the result of evaluating any existing language corpus against
  itself.
- **FR-009**: Every depth sample and its gold-standard finding MUST be self-consistent: running the
  evaluation harness with the gold file as both the "gold" and "scanner" input for the pilot
  language MUST yield 100% precision and recall with zero false positives and zero false negatives.
- **FR-010**: Each depth sample MUST be organized and named so that a reviewer can tell, without
  consulting external documentation, which vulnerability class it demonstrates and which depth shape
  it uses (single-function, inter-procedural, or cross-file).
- **FR-011**: Depth samples MUST be authored for exactly one pilot language under this feature,
  following the constitution's one-at-a-time rollout discipline. Extending depth samples to the
  remaining five languages is explicitly deferred to later features.
- **FR-012**: Each multi-file sample MUST have exactly one source-to-sink path, so that its single
  gold finding is unambiguous.
- **FR-013**: No sample introduced by this feature may contain real credentials, real production
  code, or an actually-exploitable target — unchanged from the corpus's existing standard.

### Key Entities

- **Depth Sample**: A vulnerable sample whose untrusted source and dangerous sink are separated by at
  least one function or file boundary. Two shapes exist: **inter-procedural** (one file, at least one
  intervening function) and **cross-file** (at least two files). Distinguished from the corpus's
  existing samples, which are single self-contained functions.
- **Multi-File Sample Group**: The set of files that together constitute one cross-file Depth Sample,
  related as a single logical unit and carrying exactly one gold-standard finding between them,
  located at the sink.
- **Path-Sanitized Negative Sample**: A sample in which an untrusted value genuinely crosses a
  function or file boundary but is neutralized by a sanitizing transformation before reaching the
  sink, with the sanitizer applied in a *different function* from the sink (FR-007a). The analog, for
  this feature's axis, of Rust's Unsafe-Boundary, Zig's Safety-Boundary, and C's Dangerous-Function
  Negative Samples: it exists so that a scanner cannot score well on the cheap heuristic for this
  axis, which is "any flow reaching a sink is a finding." The non-local placement of the sanitizer is
  what forces cross-boundary reasoning rather than local pattern matching.
- **Flow-Bearing Vulnerability Class**: A class whose flaw is an untrusted source reaching a
  dangerous sink, and which is therefore eligible for Depth Samples — as distinct from classes whose
  flaw is a missing check, an absent guard, or a hardcoded constant, which are not.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the pilot language's vulnerable samples, including all depth samples, have a
  matching gold-standard finding, verified by running the evaluation harness with the gold file
  against itself and observing zero false positives and zero false negatives.
- **SC-002**: A reviewer can determine which depth shape a given sample uses — single-function,
  inter-procedural, or cross-file — in under 1 minute using only file naming and organization.
- **SC-003**: Recall can be reported separately for each depth shape (single-function,
  inter-procedural, cross-file), and for at least one real off-the-shelf scanner already benchmarked
  against this corpus, its recall on the depth shapes is measurably lower than its recall on
  single-function samples of the same classes — an isolated comparison in which only the depth shape
  differs, so the difference is attributable to analysis depth rather than to class coverage.
- **SC-004**: A scanner limited to single-file analysis records a false negative for every cross-file
  sample, confirming cross-file capability is measured rather than assumed.
- **SC-005**: A scanner that flags every cross-boundary flow into a sink regardless of intervening
  sanitization produces a measurably non-zero false-positive count attributable specifically to the
  Path-Sanitized Negative Samples.
- **SC-006**: Every language corpus that existed before this feature produces a byte-identical
  gold-standard file after this feature's changes, confirming the contract change and new layout are
  additive.
- **SC-007**: The corpus taxonomy records, for every vulnerability class, either its depth-sample
  coverage or an explicit reason why the class bears no source-to-sink flow — none is left silently
  unaddressed.
- **SC-008**: The pilot language's total sample count grows by no more than roughly half again its
  pre-feature size, keeping the corpus readable end to end and confirming the feature optimized for
  discriminating power per sample rather than for volume.
- **SC-009**: The corpus's own documentation records the measured score of a scanner that reports
  every sink without following any flow, so the limit of what this feature can distinguish is a
  published number rather than a prose caveat. Specifically, such a scanner is expected to achieve
  full recall — it reports every sink, and every gold finding is located at a sink — and to be
  separated from a genuine taint-tracking scanner **only** by its precision, via the false positives
  it takes on the Path-Sanitized Negative Samples.

## Assumptions

- **Gold findings for depth samples are recorded at the sink only, as a single location.** This is
  the central design decision. It is sufficient to measure cross-boundary capability because a
  scanner that cannot follow the flow simply fails to report the sink and takes a false negative,
  which the existing harness already scores correctly. It requires no change to how findings are
  matched, and it keeps this feature independent of the deferred partial-credit work.
- **SARIF `codeFlows`-based partial-credit scoring of taint paths remains deferred** and out of scope,
  unchanged as an existing roadmap item. This feature deliberately measures whether a scanner reaches
  the right conclusion, not how much of the path it reconstructed.
- Java, Go, Python, Rust, Zig, and C have all reached full corpus coverage before this feature
  begins, satisfying the constitution's rollout prerequisite.
- One pilot language is chosen for this feature; the remaining five follow in later features, one at
  a time, consistent with how each language corpus was rolled out. The pilot is expected to be a
  language with straightforward module/import semantics, so the cross-file shape is about the
  scanner's analysis rather than about unusual language mechanics.
- Only flow-bearing classes receive depth samples (FR-006). The corpus's injection and
  untrusted-data classes are expected to qualify; classes about missing checks, absent guards, and
  hardcoded constants are expected not to.
- The existing per-class variant counts are already correct and remain entirely unchanged. An earlier
  draft of this feature proposed relaxing their enforcement from an exact match to a floor; that was
  dropped after testing showed depth samples do not interact with the existing count at all, since
  they are collected as a separate category. Removing it also removed the only change that would have
  touched all six language corpora at once.
- **SC-003 is measured against real scanners already benchmarked in this repository** rather than
  only against purpose-built fixtures, and as a per-shape breakdown rather than an aggregate. An
  aggregate recall figure would be confounded: the scanners already documented miss the large
  majority of findings, so a small aggregate movement could not be attributed to analysis depth. A
  per-shape comparison holds the scanner and the class set fixed and varies only the depth shape.
- "Synthetic" and "clearly not real production code" continue to mean what they already mean in this
  corpus's constitution.
- Each language corpus remains stored and versioned inside this repository, consistent with existing
  practice.
