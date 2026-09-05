# Feature Specification: Zig Synthetic Vulnerability Corpus

**Feature Branch**: `003-zig-corpus`

**Created**: 2026-09-05

**Status**: Draft

**Input**: User description: "Add a Zig vulnerability corpus as the fifth language in the rollout
(specs/001-java-go-python-corpus, specs/002-rust-corpus), per the constitution's Corpus Scope &
Language Rollout rule — Java, Go, Python, and Rust are already complete. Cover the same CWE Top 25
taxonomy discipline, reconsidering the memory-safety classes again for Zig's own model: unlike
Rust, Zig has no `unsafe` keyword or ownership/borrow-checker distinguishing a safe subset from a
dangerous one — instead, Zig's runtime safety checks (bounds checking, overflow checking,
null-optional-unwrap checking) are controlled by build mode (on in Debug/ReleaseSafe, off in
ReleaseFast/ReleaseSmall) and can be explicitly disabled in any scope via the
`@setRuntimeSafety(false)` builtin, which is the closest lexical analog to Rust's `unsafe` block.
Reconsider CWE-787 (out-of-bounds write), CWE-125 (out-of-bounds read), CWE-416 (use-after-free),
and CWE-119 (memory-buffer-bounds) for Zig on their own merits given this different mechanism,
rather than assuming Rust's decisions carry over unchanged."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Zig Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

A scanner-evaluation user (someone benchmarking SAST/security scanners) needs a synthetic corpus
of intentionally vulnerable Zig code, covering every vulnerability class already established for
Java, Go, Python, and Rust that also has a clean, idiomatic Zig equivalent, paired with
gold-standard findings — so a Zig-capable scanner can be benchmarked the same way scanners for the
four prior languages already are.

**Why this priority**: This is the direct continuation of the existing rollout — the sink/
sanitizer shapes are already known from four prior languages, only the idiom changes. It gives the
evaluation harness a real, usable Zig dataset immediately, independent of the memory-safety
taxonomy work in User Story 2.

**Independent Test**: Can be fully tested by generating the parity subset of the Zig corpus alone,
running the evaluation harness with the corpus's own gold-standard file as both "gold" and
"scanner" input, and confirming a perfect score (precision = recall = 1.0) with zero false
positives/negatives.

**Acceptance Scenarios**:

1. **Given** the Zig corpus's parity classes have been generated, **When** a reviewer inspects any
   sample file, **Then** exactly one matching gold-standard finding exists for it, with correct
   rule ID and file location.
2. **Given** the Zig corpus and its own gold-standard file, **When** the evaluation harness is run
   using the gold file as both inputs, **Then** the harness reports 100% precision and recall with
   no false positives or false negatives.
3. **Given** a vulnerability class already covered for Java, Go, Python, or Rust, **When** that
   class has no clean, idiomatic Zig equivalent, **Then** it is omitted for Zig with a recorded
   reason, exactly as classes are already selectively omitted per language today, rather than
   forcing an unnatural sample.

---

### User Story 2 - Memory-Safety Classes Reconsidered for Zig's Own Safety Model (Priority: P2)

A scanner-evaluation user needs Zig samples for the vulnerability classes that every
memory-managed language in this corpus omits (out-of-bounds write, out-of-bounds read,
use-after-free, and the parent memory-buffer-bounds category) — evaluated fresh against how Zig
actually works, not by assuming Rust's `unsafe`-based decisions carry over unchanged, since Zig
has no comparable keyword or ownership system at all.

**Why this priority**: This is the corpus's second opportunity (after Rust) to test a scanner's
memory-safety detection, and the first to test it against a genuinely different underlying
mechanism — Zig's danger is governed by build mode and explicit, per-scope safety-check toggles,
not by a lexically fenced "unsafe" region. It is sequenced after User Story 1 because it requires
its own taxonomy judgment calls, independent of what Rust already decided.

**Why this priority is safe to defer**: A scanner with no memory-safety detection at all still has
a fully usable benchmark from User Story 1 alone; this story adds detection depth, not a
prerequisite for basic usability.

**Independent Test**: Can be fully tested by generating just the memory-safety class subset,
running the evaluation harness with the gold file as both inputs for that subset, and confirming a
perfect score — independent of whether User Story 1's parity classes exist yet.

**Acceptance Scenarios**:

1. **Given** a Zig sample writing past the bounds of a slice or pointer's allocation with runtime
   safety checks disabled for that operation, **When** the corpus is generated, **Then** a
   CWE-787 (Out-of-bounds Write) gold-standard finding exists at that operation.
2. **Given** a Zig sample reading past the bounds of a slice or pointer's allocation with runtime
   safety checks disabled for that operation, **When** the corpus is generated, **Then** a
   CWE-125 (Out-of-bounds Read) gold-standard finding exists at that operation.
3. **Given** a Zig sample that frees memory through an allocator and then dereferences a pointer
   to that same memory, **When** the corpus is generated, **Then** a CWE-416 (Use After Free)
   gold-standard finding exists at that dereference.
4. **Given** a vulnerability class re-examined for Zig under this story, **When** it turns out
   Zig's safety model does not actually give it a clean idiomatic shape distinct from an
   already-covered class, **Then** it remains omitted for Zig with that specific reasoning
   recorded — reconsideration does not mean automatic inclusion.

---

### User Story 3 - False-Positive Discipline at Zig's Runtime-Safety Boundary (Priority: P3)

A scanner-evaluation user needs to know whether a Zig-capable scanner distinguishes a genuinely
unsound safety-disabled operation from one that is actually sound in context (e.g., an explicit
bounds check performed immediately before an operation with safety checks turned off) — so that a
scanner reporting "found every use of `@setRuntimeSafety(false)`" (or every raw-pointer
reinterpretation) isn't rewarded as if it found every vulnerability.

**Why this priority**: This directly extends the corpus's existing false-positive-measurement
principle — already required for every class via negative samples, and already extended once to
Rust's `unsafe`-block boundary — to the analogous but mechanically different axis Zig introduces:
an explicit safety-check toggle, not a lexical keyword region. It is sequenced last because it
depends on User Story 2's classes existing first — there is nothing to hold a false-positive check
against otherwise.

**Independent Test**: Can be fully tested by running a scanner (or the evaluation harness's own
gold file) against just this story's negative samples and confirming zero findings are reported
for correctly-guarded safety-disabled operations, independent of User Story 1.

**Acceptance Scenarios**:

1. **Given** a Zig sample that disables runtime safety checks for an operation but performs an
   explicit bounds/validity check immediately before it, **When** the corpus is generated, **Then**
   no gold-standard finding exists for that operation.
2. **Given** the negative samples for classes whose vulnerable shape relies on disabling runtime
   safety checks or reinterpreting raw memory, **When** a scanner under test is run against them
   and flags every such construct regardless of context, **Then** the evaluation harness reports a
   measurably non-zero false-positive count specifically attributable to those samples.
3. **Given** a class whose Zig vulnerable shape does not rely on disabling runtime safety checks
   (e.g., a race condition on ordinary shared state, or a use-after-free via an ordinary allocator
   call with no safety toggle involved), **When** that class's negative sample is authored,
   **Then** it is an ordinary negative sample with no safety-boundary-specific requirement — not
   every memory-safety-adjacent class needs this additional discipline, only the ones whose danger
   is actually gated by a safety-check toggle.

---

### Edge Cases

- What happens when a vulnerability class already covered for a prior language has no idiomatic
  Zig equivalent for a reason unrelated to memory safety? It is omitted for Zig with that specific
  reason recorded, independent of the memory-safety reconsideration in User Story 2.
- What happens when a memory-safety class's vulnerable shape would only actually corrupt memory or
  crash unpredictably if compiled and executed? The sample is written to be clearly synthetic and
  is never compiled or executed by this repository's own tooling (consistent with how the existing
  corpus already handles this for Java, Go, Python, and Rust), the same way this corpus already
  avoids actually-exploitable network-reachable targets elsewhere.
- What happens when a class's vulnerable shape depends on which build mode (Debug/ReleaseSafe vs.
  ReleaseFast/ReleaseSmall) a sample would be compiled with, rather than on anything written in the
  source itself? The corpus prefers a shape whose vulnerability is apparent from the source alone,
  regardless of build mode (e.g., an explicit `@setRuntimeSafety(false)` or a wrapping arithmetic
  operator), so a sample's status as vulnerable or safe never depends on an external compilation
  flag never recorded in the corpus.
- What happens when a scanner under test doesn't understand Zig's safety-check builtins at all
  (e.g., a scanner built only for a "typical safe" Zig subset)? User Story 1's parity classes
  remain independently usable and scoreable without the scanner needing any memory-safety
  capability.
- How does the corpus avoid the memory-safety samples resembling a real, currently-exploitable
  memory-corruption proof-of-concept?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The corpus MUST include intentionally vulnerable, synthetic Zig code samples,
  complete and independently usable, following the same self-consistency and organization
  discipline already established for Java, Go, Python, and Rust.
- **FR-002**: Every code sample MUST have a corresponding gold-standard finding recorded in SARIF
  v2.1.0 format, identifying at minimum the rule/vulnerability class, file URI, and start line of
  the vulnerable sink — unchanged from the existing corpus's gold-standard contract.
- **FR-003**: The corpus MUST re-evaluate, per class, every CWE Top 25 class already marked
  "omitted" for every prior language **specifically because of memory management** (CWE-787,
  CWE-125, CWE-416, CWE-119) against Zig's actual capability — governed by build-mode-dependent
  runtime safety checks and the `@setRuntimeSafety` builtin, not by an `unsafe` keyword or
  ownership system — and record an explicit include/omit decision with reasoning for each,
  independent of what Rust already decided for the same four classes.
- **FR-004**: For every other CWE Top 25 class already applicable to at least one prior language,
  the corpus MUST include a Zig equivalent unless Zig genuinely has no clean, idiomatic
  equivalent, in which case the class is omitted for Zig with a recorded reason — consistent with
  how classes are already selectively omitted per language today.
- **FR-005**: Each in-scope vulnerability class MUST be represented by 2-3 distinct sample
  variants for Zig, per the existing per-class variant discipline (`needs_3rd_variant` in
  `corpus/TAXONOMY.md`).
- **FR-006**: For each in-scope vulnerability class, the corpus MUST also include at least one
  clean/non-vulnerable "negative" sample demonstrating the safe equivalent, so scanner
  false-positive rate is measurable — unchanged from the existing corpus's discipline.
- **FR-007**: For each class whose Zig vulnerable shape depends on explicitly disabling a runtime
  safety check (e.g., via `@setRuntimeSafety(false)`) or on reinterpreting raw memory as a typed
  value with no validation, the corpus MUST additionally include at least one negative sample using
  that same mechanism in a way that is actually sound in context (e.g., an explicit bounds/validity
  check immediately preceding the otherwise-unchecked operation) — so a scanner cannot score well
  on these classes merely by flagging every use of the mechanism. A class whose vulnerable shape
  does not rely on such a mechanism (e.g., an ordinary data race or an ordinary
  allocate-then-free-then-reuse sequence with no safety toggle involved) is exempt from this
  requirement.
- **FR-008**: Every sample and its gold-standard finding MUST be self-consistent: running the
  evaluation harness with the gold file as both the "gold" and "scanner" input for the Zig corpus
  MUST yield 100% precision and recall with zero false positives and zero false negatives.
- **FR-009**: No sample, comment, or fixture in the corpus MUST contain real credentials, real
  production code, or an actually-exploitable target — including, for the memory-safety classes,
  code that could actually corrupt memory or crash unpredictably if compiled and executed outside
  its role as a static, synthetic sample.
- **FR-010**: Each sample file MUST be organized and named so that its vulnerability class and
  corresponding gold-standard entry are unambiguous to a reviewer without needing to cross-reference
  external documentation — the same `cwe-<id>-<slug>/{vuln_variant_N,negative_N}.zig` layout
  already used for Java, Go, Python, and Rust.
- **FR-011**: The Zig corpus MUST NOT begin until the constitution's language-rollout
  prerequisite is satisfied (Java, Go, Python, and Rust already at full coverage — see
  `corpus/STATUS.md`), and this feature's own User Story 1 classes MUST reach full coverage before
  User Story 2's memory-safety classes are started, per the same incremental-rollout discipline
  already applied across languages.
- **FR-012**: The Zig corpus's gold-standard file MUST be independently loadable and evaluable by
  the existing evaluation harness (`tools/evaluate_scanner.py`) without any modification to the
  harness itself.

### Key Entities

- **Vulnerable Sample**: A single synthetic Zig source file written to trigger one or more
  specific, known vulnerability classes at a specific, identifiable location in the file — same
  concept as the existing corpus's Vulnerable Sample, extended to Zig.
- **Memory-Safety Vulnerability Class**: A CWE Top 25 class previously omitted for every
  memory-managed language in this corpus (CWE-787, CWE-125, CWE-416, CWE-119); reconsidered for
  Zig under this feature on its own merits — Zig's pervasive, build-mode-and-toggle-gated exposure
  to memory unsafety, rather than Rust's lexically-scoped `unsafe` capability.
- **Safety-Boundary Negative Sample**: A Zig sample that uses the same safety-disabling mechanism
  (`@setRuntimeSafety(false)`, or raw-memory reinterpretation) as its class's vulnerable variants,
  in a way that is actually sound in context — the Zig-specific analog of Rust's Unsafe-Boundary
  Negative Sample, named distinctly because the underlying mechanism differs (an explicit,
  per-operation safety toggle, not a lexical keyword region) and does not apply to every
  memory-safety-adjacent class (FR-007's exemption for classes with no such toggle involved).
- **Gold-Standard Finding**: Unchanged from the existing corpus — a SARIF v2.1.0 result record
  used as ground truth by the evaluation harness.
- **Language Corpus**: Unchanged concept — the complete set of Vulnerable Samples, Negative
  Samples (including Safety-Boundary Negative Samples), and Gold-Standard Findings for Zig; the
  unit of "done" referenced by the constitution's language-rollout rule.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of Zig vulnerable samples have a matching gold-standard finding, verified by
  running the evaluation harness with the gold file against itself and observing zero false
  positives and zero false negatives.
- **SC-002**: A person unfamiliar with the corpus can identify which vulnerability class a given
  Zig sample demonstrates, and locate its gold-standard entry, in under 2 minutes using only file
  naming/organization.
- **SC-003**: `corpus/TAXONOMY.md` records an explicit, reasoned include/omit decision for CWE-787,
  CWE-125, CWE-416, and CWE-119 for Zig, decided independently of Rust's own decisions for the same
  four classes — none of the four is left silently defaulted, whether to "omitted" or to copying
  Rust's answer verbatim, without a Zig-specific reason.
- **SC-004**: Zero samples in the Zig corpus are flagged, on review, as containing real
  credentials, real production code, or code that could actually corrupt memory or crash if
  compiled and executed outside its synthetic role.
- **SC-005**: A scanner integrator can point an arbitrary Zig-capable SAST scanner at the Zig
  corpus and gold file and get a precision/recall/F1 report from the existing evaluation harness
  without needing corpus-specific code changes.
- **SC-006**: For each in-scope class, running a scanner that flags every negative sample as
  vulnerable produces a measurably non-zero false-positive count from the harness — confirming
  negative samples (including Safety-Boundary Negative Samples) are actually exercised.
- **SC-007**: For each class flagged as needing a Safety-Boundary Negative Sample under FR-007,
  running a scanner that flags every occurrence of that class's safety-disabling mechanism
  (regardless of context) produces a measurably non-zero false-positive count specifically
  attributable to that class's Safety-Boundary Negative Sample(s) — confirming the safety boundary
  is actually being tested, not merely asserted.

## Assumptions

- Java, Go, Python, and Rust have already reached full corpus coverage (confirmed in
  `corpus/STATUS.md`) before this feature begins, satisfying the constitution's language-rollout
  prerequisite.
- Zig is the fifth language in the rollout; additional languages beyond Zig (C, C++, or others)
  remain explicitly out of scope for this feature and are expected to follow in their own later
  features, one at a time.
- The CWE Top 25 Most Dangerous Software Weaknesses (2023 MITRE/CISA edition, matching
  `corpus/TAXONOMY.md`'s pinned edition) remains the coverage taxonomy for this feature; no new
  taxonomy edition is adopted mid-rollout.
- "Memory-safety classes reconsidered for Zig" is scoped to CWE-787, CWE-125, CWE-416, and CWE-119
  specifically — the same four classes already reconsidered for Rust — evaluated fresh against
  Zig's own mechanism rather than assumed to inherit Rust's answers. Classes that split between
  Java/Go (`yes`) and Python (`omitted`), already resolved for Rust by following Java/Go's
  precedent, are handled under FR-004's general per-class rule for Zig too, using whichever prior
  language's reasoning actually matches Zig's own behavior (e.g. Zig's arithmetic wrapping
  operators most resemble Rust/Java/Go's applicability for integer overflow, not Python's
  arbitrary-precision omission reason).
- Not every class whose vulnerable shape touches raw memory needs a Safety-Boundary Negative
  Sample — only classes whose vulnerability specifically depends on an explicit safety-check
  toggle or raw-memory reinterpretation (FR-007). A class reachable through ordinary Zig code with
  no such toggle (e.g., a data race on unguarded shared state) is exempt, per User Story 3
  Acceptance Scenario 3 — this may produce a different set of flagged classes than Rust's own
  `requires_unsafe_boundary_negative` set, since the two languages gate risk through different
  mechanisms.
- The evaluation harness (`tools/evaluate_scanner.py`, `tools/generate_gold.py`) already supports
  Zig with no code changes beyond adding `"zig"` to `generate_gold.py`'s `--language` choices —
  consistent with the harness's existing language-agnostic design (it operates on file-extension
  and comment-marker conventions, not language-specific parsing).
- "Synthetic" and "clearly not real production code" continue to mean what they already mean in
  this corpus's constitution — for the memory-safety classes specifically, this also means a
  sample is written to demonstrate the vulnerable *shape* without needing to actually compile and
  run to completion, the same way existing samples don't need to be deployable to be valid, and
  independent of which build mode a hypothetical compilation would use (per the Edge Cases above).
- Each language corpus is stored and versioned inside this repository, consistent with existing
  practice.
