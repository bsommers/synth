# Feature Specification: Depth Samples for the Remaining Five Languages

**Feature Branch**: `006-depth-all-languages`

**Created**: 2026-09-06

**Status**: Draft

**Input**: User description: "Roll depth samples out to the remaining five languages — Java, Go,
Rust, Zig, and C — completing the work Python piloted in specs/005-interprocedural-depth. The
contract, layout, generator support, naming convention, and tooling all already exist and need no
change: this feature is corpus content plus per-language judgment. [...] Three questions arise that
the Python pilot never faced: whether the flow-bearing memory-safety classes (CWE-787, CWE-125) get
depth samples and what shape suits an indexed access rather than a library sink; whether CWE-190
(integer overflow) is a meaningful depth shape; and what 'cross-file' actually means per language,
which is genuinely ambiguous for C where a header include is textually a single translation unit
after preprocessing. Carry forward every rule the pilot established and the subsequent real-scanner
measurement corrected — in particular that the sink must receive an already-tainted opaque value
rather than composing the dangerous value itself."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Depth Coverage for the Injection-Style Classes Across All Languages (Priority: P1) 🎯 MVP

A scanner-evaluation user benchmarking a Java, Go, Rust, Zig, or C scanner needs the same
analysis-depth measurement Python already provides: samples where the untrusted source and the
dangerous sink are separated by a function or file boundary, for the injection-style classes those
languages share with Python (command injection, SQL injection, XSS, path traversal, SSRF,
deserialization, code injection, input validation, file upload).

**Why this priority**: These nine classes are the ones the pilot already proved the approach on, so
they carry the least new risk and the most immediate value — they make five more languages
measurable on analysis depth, where today only Python is. They also cover the sinks that real
scanners are most likely to have rules for, so the resulting measurements are informative rather
than uniformly zero.

**Independent Test**: Can be fully tested by generating each language's corpus with these samples
present, running the evaluation harness with each gold file as both inputs and confirming a perfect
score, and confirming per-shape recall reports a lower figure on the depth shapes than on
single-function samples of the same classes for at least one real scanner.

**Acceptance Scenarios**:

1. **Given** a depth sample in any of the five languages, **When** the corpus is generated, **Then**
   exactly one gold-standard finding exists for it, located at the sink.
2. **Given** any of the five language corpora and its own gold file, **When** the evaluation harness
   is run with the gold file as both inputs, **Then** it reports 100% precision and recall with no
   false positives or negatives.
3. **Given** any depth sample, **When** its sink function is inspected, **Then** the sink receives an
   already-composed value and does not build the dangerous value itself — the property whose absence
   made the first cut of the pilot's cross-file samples measurably *easier* than its single-function
   ones.
4. **Given** a language corpus that gains depth samples, **When** the other five languages' gold
   files are regenerated, **Then** they are byte-identical — each language's rollout is independent.

---

### User Story 2 - Memory-Safety and Arithmetic Classes Reconsidered for Depth (Priority: P2)

A scanner-evaluation user needs depth coverage for the flow-bearing classes Python does not have —
out-of-bounds write, out-of-bounds read (Rust, Zig, C), and integer overflow (all five) — where the
attacker-controlled index, length, or operand arrives from another function or file, rather than
being visible at the dangerous operation itself.

**Why this priority**: These classes were never exercised by the pilot, and they differ in kind from
the injection classes: the dangerous operation is an indexed access or an arithmetic expression, not
a call to a recognizable library sink. That makes them the most interesting depth samples in the
corpus — a scanner cannot fall back on matching a dangerous function name, because there is no
function to match — but it also means their shape needs deciding on its merits rather than by
analogy. Sequenced after User Story 1 because it carries the new judgment.

**Why this priority is safe to defer**: User Story 1 already gives all five languages usable depth
coverage; this story adds the classes where depth measurement is sharpest, not a prerequisite for it.

**Independent Test**: Can be fully tested by generating just these classes' depth samples for the
languages that carry them and confirming self-consistency and the sink-receives-rather-than-builds
property, independent of User Story 1.

**Acceptance Scenarios**:

1. **Given** a memory-safety class where the index or length crosses a boundary before reaching an
   unchecked indexed access, **When** the corpus is generated, **Then** a gold-standard finding
   exists at that access.
2. **Given** an integer-overflow class where an untrusted operand crosses a boundary before reaching
   the overflowing arithmetic, **When** the corpus is generated, **Then** a gold-standard finding
   exists at that arithmetic.
3. **Given** either class under this story, **When** its depth shape is evaluated on its merits and
   found not to produce a sample meaningfully different from its existing single-function variants,
   **Then** it is excluded with that reasoning recorded — reconsideration does not mean automatic
   inclusion.

---

### User Story 3 - Cross-File Boundaries Defined Per Language (Priority: P3)

A scanner-evaluation user needs each language's cross-file samples to reflect what a *file boundary*
actually means for a scanner of that language — so that a sample labelled cross-file genuinely
requires resolving a reference across a compilation, module, or package boundary, rather than merely
being split across two files that a scanner reads as one unit.

**Why this priority**: This is where the five languages genuinely differ from Python and from each
other, and getting it wrong produces a sample that looks harder than it is — exactly the failure the
pilot's real-scanner measurement caught. It is sequenced last because it depends on the
single-file shapes from User Stories 1 and 2 already being correct.

**Independent Test**: Can be fully tested by confirming, per language, that each cross-file group's
sink file contains no reference to the untrusted source's origin, and that removing the source file
would leave the sink file individually unremarkable.

**Acceptance Scenarios**:

1. **Given** a cross-file group in any of the five languages, **When** the corpus is generated,
   **Then** exactly one gold-standard finding exists for the group, located in the file containing
   the sink, and no finding exists for the file containing the source.
2. **Given** a language whose toolchain imposes a structural constraint on how files in one directory
   may relate — for example a build system requiring all files in a directory to belong to a single
   compilation unit — **When** that language's cross-file groups are laid out, **Then** the layout
   satisfies that constraint, so real scanners for that language can actually analyze the group.
3. **Given** a language where splitting a sample across two files does **not** create a boundary a
   scanner must cross — because the files are combined into one unit before analysis — **When** its
   cross-file shape is chosen, **Then** a shape that creates a genuine boundary is used instead, or
   the language is documented as having no meaningful cross-file distinction.

---

### Edge Cases

- What happens when a class is flow-bearing and applicable to a language, but its depth shape would
  be indistinguishable from an existing single-function variant? It is excluded for that language
  with the reason recorded, consistent with the pilot's rule that added mass is not added signal.
- What happens when a language's dangerous operation is an operator rather than a call (an indexed
  access, an arithmetic expression)? The sink still receives the untrusted value from elsewhere; what
  changes is that no library-name heuristic can find it at all, which makes the sample a sharper
  depth measurement rather than a weaker one.
- What happens when a scanner reports the *source* file of a cross-file sample instead of the sink?
  It takes both a false positive and a false negative, as observed for a real scanner during the
  pilot. That is the intended behaviour: recognizing a suspicious value is not the same as knowing
  it reaches a sink.
- What happens if a language's samples would grow the corpus disproportionately? Each language is
  held to the same proportional guard rail the pilot used, so the corpus stays readable end to end
  and the feature cannot drift from discrimination toward bulk.
- What happens to the five languages not being worked on at any given moment? Their corpora and gold
  files must remain byte-identical, so a regression is always attributable to the language currently
  being changed.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Depth samples MUST be added for Java, Go, Rust, Zig, and C, covering the classes that
  are both applicable to that language and flow-bearing, per the corpus taxonomy.
- **FR-002**: Each depth sample MUST have exactly one corresponding gold-standard finding, located at
  its sink, in the same SARIF form and matched on the same fields as every existing finding — no
  change to how findings are matched and no taint path in the ground truth.
- **FR-003**: The sink function of every depth sample MUST receive an already-composed dangerous
  value rather than building one from its own inputs, so the sample cannot be flagged by examining
  the sink in isolation.
- **FR-004**: For each class receiving depth samples in a given language, that language MUST also
  receive a negative sample in which the flow genuinely crosses the same boundary but is neutralized
  by a sanitizing transformation applied in a **different function** from the sink.
- **FR-005**: The flow-bearing memory-safety classes (out-of-bounds write, out-of-bounds read) and
  the integer-overflow class MUST each receive an explicit include-or-exclude decision per applicable
  language, with reasoning recorded — none may be silently included by analogy to the injection
  classes or silently omitted.
- **FR-006**: Each language's cross-file shape MUST be defined in terms of a boundary a scanner for
  that language must actually cross, and MUST satisfy any structural constraint that language's
  common tooling imposes on files sharing a directory.
- **FR-007**: Where a language provides no meaningful cross-file boundary for a sample of this kind,
  that MUST be recorded as an explicit finding for that language rather than worked around with a
  sample that only appears to span files.
- **FR-008**: Depth samples MUST remain a category distinct from vulnerable variants, never counted
  toward any class's existing variant requirement — unchanged from the pilot.
- **FR-009**: Adding depth samples to one language MUST leave every other language's samples and gold
  file byte-identical.
- **FR-010**: Every language's corpus MUST remain self-consistent: running the evaluation harness with
  its gold file as both inputs MUST yield 100% precision and recall with zero false positives and
  negatives.
- **FR-011**: Languages MUST be rolled out one at a time, each reaching complete depth coverage before
  the next begins, consistent with the rollout discipline used for every prior corpus feature.
- **FR-012**: Depth samples MUST be applied only to flow-bearing classes; classes whose flaw is a
  missing check, a hardcoded constant, an ordering error, a lifetime error, or a synchronization
  error remain excluded, unchanged from the pilot.
- **FR-013**: No sample introduced by this feature may contain real credentials, real production code,
  or an actually-exploitable target; for the memory-safety classes specifically, no sample may
  constitute a usable memory-corruption exploit primitive.

### Key Entities

- **Depth Sample**: Unchanged from the pilot — a vulnerable sample whose untrusted source and
  dangerous sink are separated by at least one function or file boundary, in either the
  inter-procedural or cross-file shape.
- **Language Cross-File Boundary**: The specific construct that constitutes a file boundary for a
  given language's scanners — the unit a scanner must resolve a reference across. Distinct per
  language, and the reason a single definition of "cross-file" cannot be applied uniformly.
- **Operator Sink**: A dangerous operation that is a language operator rather than a library call —
  an unchecked indexed access, or an arithmetic expression that overflows. Distinguished because no
  library-name heuristic can locate it, making depth the only way a scanner can find it.
- **Path-Sanitized Negative Sample**: Unchanged from the pilot, including the requirement that the
  sanitizer sit in a different function from the sink.
- **Flow-Bearing Vulnerability Class**: Unchanged from the pilot — recorded once, language
  independently, in the corpus taxonomy.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All five languages' corpora remain 100% self-consistent after their depth samples land,
  verified by running the evaluation harness with each gold file against itself.
- **SC-002**: Every depth sample in every language satisfies the sink-receives-rather-than-builds
  property, verified structurally rather than by review.
- **SC-003**: For at least one real off-the-shelf scanner per language where one exists, recall on the
  depth shapes is measurably lower than recall on single-function samples of the same classes.
- **SC-004**: Each of the six languages has a recorded cross-file boundary definition, or a recorded
  finding that it has no meaningful one.
- **SC-005**: The memory-safety and integer-overflow classes each carry an explicit, reasoned
  include-or-exclude decision per applicable language.
- **SC-006**: Regenerating any language's gold file changes only that language's — the other five stay
  byte-identical throughout the rollout.
- **SC-007**: Each language's sample count grows by no more than roughly half again its pre-feature
  size, keeping the corpus readable end to end.
- **SC-008**: A reviewer can determine any sample's depth shape from file naming and organization
  alone, in under 1 minute, in every language.

## Assumptions

- Python's depth coverage is complete and its rules are settled, including the correction made after
  the pilot's real-scanner measurement: the sink must receive rather than build the dangerous value.
  That rule is treated as established and is applied to all five languages from the start.
- The generator, layout contract, marker format, naming convention, and per-shape recall tooling all
  already support depth samples and need no change for this feature. Only corpus content and taxonomy
  notes are added.
- Gold findings remain a single location at the sink, with `codeFlows`-based partial-credit scoring
  still deferred as an existing roadmap item.
- The eligible class set per language is determined by the taxonomy and is not re-litigated here:
  Java 10, Go 10, Rust 12, Zig 12, C 12. What this feature decides is the *shape* of the samples for
  the classes the pilot never covered, not which classes are eligible.
- Not every eligible class necessarily receives every shape. Following the pilot, all eligible classes
  receive an inter-procedural sample and a Path-Sanitized Negative, while cross-file samples are
  authored for a representative subset per language — cross-file capability is a single scanner
  property, and testing it across several varied sinks measures it as well as testing it everywhere
  would, at a fraction of the reading cost.
- Real scanners are not available for every language in every environment. Where a scanner cannot be
  run, the corpus's own modelled fixtures still validate the samples' structure, and the real-scanner
  measurement is recorded as outstanding rather than implied.
- Each language corpus remains stored and versioned in this repository, consistent with existing
  practice.
