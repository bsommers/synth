# Feature Specification: C Synthetic Vulnerability Corpus

**Feature Branch**: `004-c-corpus`

**Created**: 2026-09-06

**Status**: Draft

**Input**: User description: "Add a C vulnerability corpus as the sixth language in the rollout
(specs/001-java-go-python-corpus, specs/002-rust-corpus, specs/003-zig-corpus), per the
constitution's Corpus Scope & Language Rollout rule — Java, Go, Python, Rust, and Zig are all
already complete. Cover the same CWE Top 25 taxonomy discipline, reconsidering the memory-safety
classes a third time for C's own model: unlike Rust (which gates danger behind the `unsafe` keyword
plus an ownership/borrow-checker) and unlike Zig (which gates it behind build-mode runtime safety
checks and the `@setRuntimeSafety(false)` toggle), C has no safe subset and no safety-check
mechanism at all — every pointer dereference, every array index, and every buffer operation is
unchecked, always, in every build mode. Reconsider CWE-787 (out-of-bounds write), CWE-125
(out-of-bounds read), CWE-416 (use-after-free), and CWE-119 (memory-buffer-bounds) for C on their
own merits given this — in particular, whether CWE-119 remains subsumed by CWE-787/CWE-125 as it
was for both Rust and Zig, or whether C's unbounded-library-function family (strcpy/gets/sprintf)
is a genuinely distinguishable shape deserving its own class. Also reconsider the
false-positive-discipline layer itself: Rust required a 7-class Unsafe-Boundary Negative Sample set
and Zig a narrower 5-class Safety-Boundary Negative Sample set, both keyed to an explicit syntactic
danger marker in the source. C has no such marker at all. Determine what, if anything, plays that
role for C — for example the dangerous-function/banned-function heuristic that real C linters
(flawfinder, RATS, cppcheck) actually implement, where a sound call to strcpy/memcpy is
indistinguishable by name alone from an unsound one — rather than assuming either predecessor's
answer carries over unchanged, or that the concept simply does not apply to C."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - C Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

A scanner-evaluation user (someone benchmarking SAST/security scanners) needs a synthetic corpus of
intentionally vulnerable C code, covering every vulnerability class already established for Java,
Go, Python, Rust, and Zig that also has a clean, idiomatic C equivalent, paired with gold-standard
findings — so a C-capable scanner can be benchmarked the same way scanners for the five prior
languages already are.

**Why this priority**: This is the direct continuation of the existing rollout — the sink/sanitizer
shapes are already known from five prior languages, only the idiom changes. It gives the evaluation
harness a real, usable C dataset immediately, independent of the memory-safety taxonomy work in
User Story 2. C is also the single most consequential language for this corpus to cover: it is the
language most SAST tooling was originally built for, and the one where scanner quality varies most
widely in practice.

**Independent Test**: Can be fully tested by generating the parity subset of the C corpus alone,
running the evaluation harness with the corpus's own gold-standard file as both "gold" and
"scanner" input, and confirming a perfect score (precision = recall = 1.0) with zero false
positives/negatives.

**Acceptance Scenarios**:

1. **Given** the C corpus's parity classes have been generated, **When** a reviewer inspects any
   sample file, **Then** exactly one matching gold-standard finding exists for it, with correct
   rule ID and file location.
2. **Given** the C corpus and its own gold-standard file, **When** the evaluation harness is run
   using the gold file as both inputs, **Then** the harness reports 100% precision and recall with
   no false positives or false negatives.
3. **Given** a vulnerability class already covered for a prior language, **When** that class has no
   clean, idiomatic C equivalent, **Then** it is omitted for C with a recorded reason, exactly as
   classes are already selectively omitted per language today, rather than forcing an unnatural
   sample.

---

### User Story 2 - Memory-Safety Classes Reconsidered for C's Absence of a Safety Model (Priority: P2)

A scanner-evaluation user needs C samples for the vulnerability classes that every memory-managed
language in this corpus omits (out-of-bounds write, out-of-bounds read, use-after-free, and the
parent memory-buffer-bounds category) — evaluated fresh against how C actually works, not by
assuming Rust's `unsafe`-based or Zig's toggle-based decisions carry over, since C has neither
mechanism and draws no line at all between a safe and a dangerous subset of the language.

**Why this priority**: This is the corpus's third opportunity to test a scanner's memory-safety
detection, and the first against a language where memory unsafety is not gated by *anything* —
neither a keyword nor a toggle. It is the canonical setting for these classes, and the one real
scanners are most often built and tuned for. It is sequenced after User Story 1 because it requires
its own taxonomy judgment calls, independent of what Rust and Zig already decided.

**Why this priority is safe to defer**: A scanner with no memory-safety detection at all still has a
fully usable benchmark from User Story 1 alone; this story adds detection depth, not a prerequisite
for basic usability.

**Independent Test**: Can be fully tested by generating just the memory-safety class subset, running
the evaluation harness with the gold file as both inputs for that subset, and confirming a perfect
score — independent of whether User Story 1's parity classes exist yet.

**Acceptance Scenarios**:

1. **Given** a C sample writing past the bounds of an array or heap allocation, **When** the corpus
   is generated, **Then** a CWE-787 (Out-of-bounds Write) gold-standard finding exists at that
   operation.
2. **Given** a C sample reading past the bounds of an array or heap allocation, **When** the corpus
   is generated, **Then** a CWE-125 (Out-of-bounds Read) gold-standard finding exists at that
   operation.
3. **Given** a C sample that frees heap memory and then dereferences a pointer to that same memory,
   **When** the corpus is generated, **Then** a CWE-416 (Use After Free) gold-standard finding
   exists at that dereference.
4. **Given** CWE-119 (the parent memory-buffer-bounds category), **When** it is re-examined for C,
   **Then** an explicit include-or-omit decision is recorded with C-specific reasoning — in
   particular addressing whether C's unbounded-library-function family constitutes a shape
   genuinely distinguishable from CWE-787/CWE-125, or remains subsumed by them as it was for both
   Rust and Zig. Reconsideration does not mean automatic inclusion, and prior languages' omission
   does not mean automatic exclusion.

---

### User Story 3 - False-Positive Discipline Where C Offers No Syntactic Danger Marker (Priority: P3)

A scanner-evaluation user needs to know whether a C-capable scanner distinguishes a genuinely
dangerous operation from a superficially identical one that is actually sound in context — so that
a scanner whose entire heuristic is "report every call to a banned function" (the heuristic real C
linters such as flawfinder, RATS, and cppcheck actually implement) is not rewarded as if it found
every vulnerability.

**Why this priority**: This extends the corpus's existing false-positive-measurement principle —
already required for every class via negative samples, extended once to Rust's `unsafe`-block
boundary and again to Zig's safety-toggle boundary — to the axis C introduces. C is the case where
the previous two languages' framing genuinely does not transfer: there is no `unsafe` keyword and no
safety toggle, so there is no syntactic danger marker to guard. What plays that role in C is not a
language construct at all but a *library-call name* — a sound `strcpy` into a provably-large-enough
destination is indistinguishable, by name alone, from an unsound one. This makes it the most
realistic false-positive axis in the corpus, because name-based flagging is precisely what
real-world C tooling does. It is sequenced last because it depends on User Story 2's classes
existing first — there is nothing to hold a false-positive check against otherwise.

**Independent Test**: Can be fully tested by running a scanner (or the evaluation harness's own gold
file) against just this story's negative samples and confirming zero findings are reported for
sound calls to flagged-by-name functions, independent of User Story 1.

**Acceptance Scenarios**:

1. **Given** a C sample that calls a function commonly treated as inherently dangerous (e.g. a
   bulk-copy or command-execution routine) in a way that is provably sound in context — a
   destination whose size is known to exceed the source's, or a fully literal, non-attacker-
   influenced argument — **When** the corpus is generated, **Then** no gold-standard finding exists
   for that call.
2. **Given** the negative samples for classes whose C vulnerable shape is expressed through such a
   function, **When** a scanner under test is run against them and flags every call to that function
   by name regardless of context, **Then** the evaluation harness reports a measurably non-zero
   false-positive count specifically attributable to those samples.
3. **Given** a class whose C vulnerable shape involves no such by-name-flaggable function at all
   (e.g. an out-of-bounds access written as ordinary pointer arithmetic or array indexing, a
   use-after-free expressed as an ordinary dereference, or a race on unguarded shared state),
   **When** that class's negative sample is authored, **Then** it is an ordinary negative sample
   with no additional by-name discipline requirement — the set of classes needing this extra
   discipline is determined by C's own mechanism and is expected to differ from both Rust's
   seven-class and Zig's five-class sets.

---

### Edge Cases

- What happens when a vulnerability class already covered for a prior language has no idiomatic C
  equivalent for a reason unrelated to memory safety? It is omitted for C with that specific reason
  recorded, independent of the memory-safety reconsideration in User Story 2.
- What happens when a memory-safety class's vulnerable shape would actually corrupt memory, crash,
  or be exploitable if compiled and executed? The sample is written to be clearly synthetic and is
  never compiled or executed by this repository's own tooling (consistent with how the existing
  corpus already handles this for Java, Go, Python, Rust, and Zig), the same way this corpus already
  avoids actually-exploitable network-reachable targets elsewhere. This constraint binds
  particularly tightly for C, where the canonical vulnerable shapes for these classes are also the
  canonical shapes of real, weaponizable memory-corruption primitives — samples MUST demonstrate the
  flawed *pattern* without constituting a usable exploit primitive (no shellcode, no crafted
  overwrite of a return address or function pointer to a chosen target, no ROP-gadget scaffolding).
- What happens when a class's vulnerable shape is undefined behavior that a modern compiler might
  optimize away entirely (e.g. signed integer overflow)? The corpus prefers a shape whose
  vulnerability is apparent from the source alone, so a sample's status as vulnerable or safe never
  depends on a compiler version, an optimization level, or a platform's implementation-defined
  behavior — the same source-visibility principle already applied to Zig's build modes.
- What happens when a C vulnerable shape depends on a platform-specific or non-standard library
  function? The corpus prefers standard-library-only shapes so samples remain readable and portable
  as static artifacts, consistent with the stdlib-only discipline already applied to Rust and Zig.
- What happens when a scanner under test only reports findings by banned-function name and has no
  dataflow analysis at all? User Story 1's parity classes remain independently usable and scoreable,
  and User Story 3 is precisely the measurement that distinguishes such a scanner from one that
  actually reasons about context.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The corpus MUST include intentionally vulnerable, synthetic C code samples, complete
  and independently usable, following the same self-consistency and organization discipline already
  established for Java, Go, Python, Rust, and Zig.
- **FR-002**: Every code sample MUST have a corresponding gold-standard finding recorded in SARIF
  v2.1.0 format, identifying at minimum the rule/vulnerability class, file URI, and start line of
  the vulnerable sink — unchanged from the existing corpus's gold-standard contract.
- **FR-003**: The corpus MUST re-evaluate, per class, every CWE Top 25 class already marked
  "omitted" for every memory-managed language in this corpus **specifically because of memory
  management** (CWE-787, CWE-125, CWE-416, CWE-119) against C's actual capability — where memory
  unsafety is ungated, pervasive, and available in every build mode with no keyword, toggle, or
  ownership system involved — and record an explicit include/omit decision with reasoning for each,
  independent of what Rust and Zig already decided for the same four classes.
- **FR-004**: For every other CWE Top 25 class already applicable to at least one prior language,
  the corpus MUST include a C equivalent unless C genuinely has no clean, idiomatic equivalent, in
  which case the class is omitted for C with a recorded reason — consistent with how classes are
  already selectively omitted per language today.
- **FR-005**: Each in-scope vulnerability class MUST be represented by 2-3 distinct sample variants
  for C, per the existing per-class variant discipline (`needs_3rd_variant` in
  `corpus/TAXONOMY.md`).
- **FR-006**: For each in-scope vulnerability class, the corpus MUST also include at least one
  clean/non-vulnerable "negative" sample demonstrating the safe equivalent, so scanner
  false-positive rate is measurable — unchanged from the existing corpus's discipline.
- **FR-007**: For each class whose C vulnerable shape is expressed through a standard-library
  function that a name-based scanner would flag on sight regardless of context, the corpus MUST
  additionally include at least one negative sample calling that same function in a way that is
  actually sound in context — so a scanner cannot score well on these classes merely by reporting
  every call to that function by name. A class whose C vulnerable shape involves no such
  by-name-flaggable function (e.g. one written as ordinary array indexing, pointer arithmetic, or
  unguarded shared-state access) is exempt from this requirement. The specific set of classes this
  applies to MUST be derived from C's own mechanism and recorded per class, not inherited from
  Rust's `requires_unsafe_boundary_negative` set or Zig's `requires_safety_boundary_negative` set.
- **FR-008**: Every sample and its gold-standard finding MUST be self-consistent: running the
  evaluation harness with the gold file as both the "gold" and "scanner" input for the C corpus MUST
  yield 100% precision and recall with zero false positives and zero false negatives.
- **FR-009**: No sample, comment, or fixture in the corpus MUST contain real credentials, real
  production code, or an actually-exploitable target — including, for the memory-safety classes,
  anything that would function as a usable memory-corruption exploit primitive (shellcode, a crafted
  overwrite targeting a specific return address or function pointer, or ROP scaffolding) rather than
  a static demonstration of a flawed pattern.
- **FR-010**: Each sample file MUST be organized and named so that its vulnerability class and
  corresponding gold-standard entry are unambiguous to a reviewer without needing to cross-reference
  external documentation — the same `cwe-<id>-<slug>/{vuln_variant_N,negative_N}.c` layout already
  used for the five prior languages.
- **FR-011**: The C corpus MUST NOT begin until the constitution's language-rollout prerequisite is
  satisfied (Java, Go, Python, Rust, and Zig already at full coverage — see `corpus/STATUS.md`), and
  this feature's own User Story 1 classes MUST reach full coverage before User Story 2's
  memory-safety classes are started, per the same incremental-rollout discipline already applied
  across languages.
- **FR-012**: The C corpus's gold-standard file MUST be independently loadable and evaluable by the
  existing evaluation harness (`tools/evaluate_scanner.py`) without any modification to the harness
  itself.

### Key Entities

- **Vulnerable Sample**: A single synthetic C source file written to trigger one specific, known
  vulnerability class at a specific, identifiable location in the file — same concept as the
  existing corpus's Vulnerable Sample, extended to C.
- **Memory-Safety Vulnerability Class**: A CWE Top 25 class previously omitted for every
  memory-managed language in this corpus (CWE-787, CWE-125, CWE-416, CWE-119); reconsidered for C
  under this feature on its own merits — C's ungated, always-available memory unsafety, rather than
  Rust's lexically-scoped `unsafe` capability or Zig's per-scope safety-check toggle.
- **Dangerous-Function Negative Sample**: A C sample that calls the same standard-library function
  as its class's vulnerable variants — one a name-based scanner would flag on sight — in a way that
  is actually sound in context. This is C's analog of Rust's Unsafe-Boundary Negative Sample and
  Zig's Safety-Boundary Negative Sample, named distinctly because what a naive scanner over-flags in
  C is not a language construct marking danger (C has none) but a library-call *name*, and because
  the set of classes it applies to is derived independently rather than inherited (FR-007).
- **Gold-Standard Finding**: Unchanged from the existing corpus — a SARIF v2.1.0 result record used
  as ground truth by the evaluation harness.
- **Language Corpus**: Unchanged concept — the complete set of Vulnerable Samples, Negative Samples
  (including Dangerous-Function Negative Samples), and Gold-Standard Findings for C; the unit of
  "done" referenced by the constitution's language-rollout rule.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of C vulnerable samples have a matching gold-standard finding, verified by
  running the evaluation harness with the gold file against itself and observing zero false
  positives and zero false negatives.
- **SC-002**: A person unfamiliar with the corpus can identify which vulnerability class a given C
  sample demonstrates, and locate its gold-standard entry, in under 2 minutes using only file
  naming/organization.
- **SC-003**: `corpus/TAXONOMY.md` records an explicit, reasoned include/omit decision for CWE-787,
  CWE-125, CWE-416, and CWE-119 for C, decided independently of Rust's and Zig's decisions for the
  same four classes — none of the four is left silently defaulted, whether to "omitted" or to
  copying a predecessor's answer verbatim, without a C-specific reason.
- **SC-004**: Zero samples in the C corpus are flagged, on review, as containing real credentials,
  real production code, or anything usable as a memory-corruption exploit primitive rather than a
  static demonstration of a flawed pattern.
- **SC-005**: A scanner integrator can point an arbitrary C-capable SAST scanner at the C corpus and
  gold file and get a precision/recall/F1 report from the existing evaluation harness without
  needing corpus-specific code changes.
- **SC-006**: For each in-scope class, running a scanner that flags every negative sample as
  vulnerable produces a measurably non-zero false-positive count from the harness — confirming
  negative samples (including Dangerous-Function Negative Samples) are actually exercised.
- **SC-007**: For each class flagged as needing a Dangerous-Function Negative Sample under FR-007,
  running a scanner that flags every call to that class's associated function by name (regardless of
  context) produces a measurably non-zero false-positive count specifically attributable to that
  class's Dangerous-Function Negative Sample(s) — confirming the by-name over-flagging axis is
  actually being tested, not merely asserted.

## Assumptions

- Java, Go, Python, Rust, and Zig have already reached full corpus coverage (confirmed in
  `corpus/STATUS.md`) before this feature begins, satisfying the constitution's language-rollout
  prerequisite.
- C is the sixth language in the rollout; additional languages beyond C (C++, or others) remain
  explicitly out of scope for this feature and are expected to follow in their own later features,
  one at a time.
- The CWE Top 25 Most Dangerous Software Weaknesses (2023 MITRE/CISA edition, matching
  `corpus/TAXONOMY.md`'s pinned edition) remains the coverage taxonomy for this feature; no new
  taxonomy edition is adopted mid-rollout.
- "Memory-safety classes reconsidered for C" is scoped to CWE-787, CWE-125, CWE-416, and CWE-119
  specifically — the same four classes already reconsidered for Rust and again for Zig — evaluated
  fresh against C's own (absent) safety model rather than assumed to inherit either predecessor's
  answers. CWE-119 in particular is genuinely open for C in a way it was not for Rust or Zig, since
  C's unbounded-library-function family has no counterpart in either predecessor.
- Classes that split between Java/Go (`yes`) and Python (`omitted`) — already resolved for Rust and
  Zig by following Java/Go's precedent — are handled under FR-004's general per-class rule for C
  too, using whichever prior language's reasoning actually matches C's own behavior.
- Not every class whose vulnerable shape touches raw memory needs a Dangerous-Function Negative
  Sample — only classes whose C shape actually routes through a by-name-flaggable standard-library
  function (FR-007). A class reachable through ordinary indexing, pointer arithmetic, or unguarded
  shared state is exempt, per User Story 3 Acceptance Scenario 3. This is expected to produce a
  different set of flagged classes than either Rust's or Zig's, since all three languages expose
  risk through different mechanisms — and unlike both predecessors, C's set is keyed to library-call
  names rather than to any language construct.
- The evaluation harness (`tools/evaluate_scanner.py`, `tools/generate_gold.py`) already supports C
  with no code changes beyond adding `"c"` to `generate_gold.py`'s `--language` choices — consistent
  with the harness's existing language-agnostic design (it operates on file-extension and
  comment-marker conventions, not language-specific parsing).
- C samples are authored against standard C (C99 or later) using only the standard library, and are
  never compiled or executed by this repository's own tooling — consistent with how Rust and Zig
  samples are already treated. No build system, compiler, or toolchain is added to this repository
  or its CI for this feature.
- "Synthetic" and "clearly not real production code" continue to mean what they already mean in this
  corpus's constitution — for the memory-safety classes specifically, this also means a sample
  demonstrates the vulnerable *shape* without needing to actually compile and run to completion, and
  without constituting a usable exploit primitive (per the Edge Cases above).
- Each language corpus is stored and versioned inside this repository, consistent with existing
  practice.
