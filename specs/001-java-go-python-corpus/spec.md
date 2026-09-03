# Feature Specification: Java, Go & Python Synthetic Vulnerability Corpus

**Feature Branch**: `001-java-go-python-corpus`

**Created**: 2026-09-03

**Status**: Draft

**Input**: User description: "java, go, python synthetic vulnerability corpus"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Java Vulnerability Corpus (Priority: P1)

A scanner-evaluation user (someone benchmarking SAST/security scanners) needs a synthetic
corpus of intentionally vulnerable Java code, each sample paired with a gold-standard finding
record, so they can run any Java-capable scanner against it and score the scanner's results.

**Why this priority**: Java is the first language named and gives the evaluation harness (see
project constitution) its first real, non-toy dataset to validate against. Without at least one
complete language corpus, the harness built in the prior effort has nothing meaningful to score.

**Independent Test**: Can be fully tested by generating the Java corpus alone, running the
evaluation harness with the corpus's own gold-standard file as both "gold" and "scanner" input,
and confirming a perfect score (precision = recall = 1.0) with zero false positives/negatives.

**Acceptance Scenarios**:

1. **Given** the Java corpus has been generated, **When** a reviewer inspects any sample file,
   **Then** exactly one (or more, if the sample is intentionally multi-vulnerability) matching
   gold-standard finding exists for it, with correct rule ID and file location.
2. **Given** the Java corpus and its own gold-standard file, **When** the evaluation harness is
   run using the gold file as both inputs, **Then** the harness reports 100% precision and
   recall with no false positives or false negatives.
3. **Given** the Java corpus, **When** a reviewer inspects the set of vulnerability classes
   covered, **Then** every class in the agreed coverage list (see Assumptions) has at least the
   agreed minimum number of samples.

---

### User Story 2 - Go Vulnerability Corpus (Priority: P2)

A scanner-evaluation user needs the same kind of synthetic, gold-annotated vulnerable-code
corpus for Go, so Go-capable scanners can be benchmarked the same way Java scanners are.

**Why this priority**: Go is the second named language. It is independently valuable — a team
benchmarking only Go scanners gets full value from this story without Java or Python existing —
but it follows Java in the stated language order and in the constitution's "complete one
language before starting the next" rule.

**Independent Test**: Can be fully tested the same way as User Story 1, but scoped entirely to
the Go corpus and its own gold-standard file, independent of whether Java or Python corpora
exist yet.

**Acceptance Scenarios**:

1. **Given** the Go corpus has been generated, **When** a reviewer inspects any sample file,
   **Then** exactly one (or more, for intentionally multi-vulnerability samples) matching
   gold-standard finding exists for it, with correct rule ID and file location.
2. **Given** the Go corpus and its own gold-standard file, **When** the evaluation harness is
   run using the gold file as both inputs, **Then** the harness reports 100% precision and
   recall with no false positives or false negatives.
3. **Given** the Go corpus, **When** a reviewer inspects the set of vulnerability classes
   covered, **Then** every class in the agreed coverage list (see Assumptions) has at least the
   agreed minimum number of samples.

---

### User Story 3 - Python Vulnerability Corpus (Priority: P3)

A scanner-evaluation user needs the same kind of synthetic, gold-annotated vulnerable-code
corpus for Python, so Python-capable scanners can be benchmarked the same way Java and Go
scanners are.

**Why this priority**: Python is the third named language, completing the initial three-language
rollout the constitution calls for. It is independently valuable on its own, but is sequenced
last to match the stated language order.

**Independent Test**: Can be fully tested the same way as User Story 1, but scoped entirely to
the Python corpus and its own gold-standard file, independent of whether Java or Go corpora
exist yet.

**Acceptance Scenarios**:

1. **Given** the Python corpus has been generated, **When** a reviewer inspects any sample file,
   **Then** exactly one (or more, for intentionally multi-vulnerability samples) matching
   gold-standard finding exists for it, with correct rule ID and file location.
2. **Given** the Python corpus and its own gold-standard file, **When** the evaluation harness
   is run using the gold file as both inputs, **Then** the harness reports 100% precision and
   recall with no false positives or false negatives.
3. **Given** the Python corpus, **When** a reviewer inspects the set of vulnerability classes
   covered, **Then** every class in the agreed coverage list (see Assumptions) has at least the
   agreed minimum number of samples.

---

### Edge Cases

- What happens when a single code sample legitimately contains more than one distinct
  vulnerability (e.g., a SQL-injection sink reachable through two different tainted inputs)? The
  gold-standard file must record each as a separate finding rather than collapsing them into one.
- How does the corpus handle a vulnerability class that has no clean, idiomatic equivalent in one
  of the three languages? The class is simply omitted for that language and the gap is recorded,
  rather than forcing an unnatural sample.
- What happens if a generated sample would actually be safe in a real deployment (e.g., a
  hardcoded-secret sample where the "secret" is an obvious placeholder)? Samples must remain
  clearly synthetic per the constitution while still using the same code shape a real scanner
  rule targets for that vulnerability class — "realistic" is judged against that shape, not
  against whether the sample could run in production.
- How does the corpus avoid overlapping with or resembling any real, currently-exploitable
  production system?
- What happens when a scanner under test doesn't support one of the three languages at all? The
  corpus for the other languages remains independently usable.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The corpus MUST include intentionally vulnerable, synthetic code samples for
  Java, Go, and Python, with each language's set complete and usable independently of the
  other two.
- **FR-002**: Every code sample MUST have a corresponding gold-standard finding recorded in
  SARIF v2.1.0 format, per the project constitution, identifying at minimum the rule/vulnerability
  class, file URI, and start line of the vulnerable sink.
- **FR-003**: The corpus MUST cover, at minimum, the vulnerability classes in the current CWE
  Top 25 Most Dangerous Software Weaknesses list, for each of the three languages. Mapping
  additional taxonomies (MITRE ATT&CK, MITRE ATLAS) onto these same classes is explicitly
  deferred to a later phase (see Assumptions) and is not required for this feature's "done".
- **FR-004**: Each in-scope vulnerability class MUST be represented by 2-3 distinct sample
  variants per language (e.g. differing sink shapes, call paths, or light obfuscation), so the
  harness can assess more than bare rule presence.
- **FR-005**: For each in-scope vulnerability class and language, the corpus MUST also include
  at least one clean/non-vulnerable "negative" sample demonstrating the safe equivalent (e.g. a
  parameterized-query version alongside a SQL-injection version), so scanner false-positive rate
  is measurable and not just recall.
- **FR-006**: Every sample and its gold-standard finding MUST be self-consistent: running the
  evaluation harness with the gold file as both the "gold" and "scanner" input for a language
  MUST yield 100% precision and recall with zero false positives and zero false negatives.
- **FR-007**: No sample, comment, or fixture in the corpus MUST contain real credentials, real
  production code, or an actually-exploitable network-reachable target, per the constitution's
  Data & Artifact Standards.
- **FR-008**: Each sample file MUST be organized and named so that its language, vulnerability
  class, and corresponding gold-standard entry are unambiguous to a reviewer without needing to
  cross-reference external documentation.
- **FR-009**: The Java corpus MUST reach full coverage of the agreed vulnerability-class list
  before the Go corpus is started, and the Go corpus MUST reach full coverage before the Python
  corpus is started, per the constitution's language-rollout rule.
- **FR-010**: Each language's gold-standard file MUST be independently loadable and evaluable by
  the existing evaluation harness without modification to the harness itself.

### Key Entities

- **Vulnerable Sample**: A single synthetic source file (Java, Go, or Python) written to trigger
  one or more specific, known vulnerability classes at a specific, identifiable location in the
  file.
- **Vulnerability Class**: A named category of weakness (e.g., SQL injection, path traversal,
  hardcoded secret) that one or more samples are written to demonstrate; maps to a rule
  identifier used in the gold-standard record.
- **Gold-Standard Finding**: A SARIF v2.1.0 result record describing exactly where a known
  vulnerability lives in a Vulnerable Sample (rule ID, file URI, start line), used as ground
  truth by the evaluation harness.
- **Negative Sample**: A synthetic source file that is the safe/clean counterpart to a
  Vulnerable Sample for the same vulnerability class (e.g. the parameterized-query version of a
  SQL-injection sample), included so scanner false-positive rate can be measured; carries no
  gold-standard finding of its own.
- **Language Corpus**: The complete set of Vulnerable Samples, Negative Samples, and
  Gold-Standard Findings for one language (Java, Go, or Python); the unit of "done" referenced by
  the constitution's language-rollout rule.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For each of the three languages, 100% of vulnerable samples have a matching
  gold-standard finding, verified by running the evaluation harness with the gold file against
  itself and observing zero false positives and zero false negatives.
- **SC-002**: A person unfamiliar with the corpus can identify which vulnerability class a given
  sample demonstrates, and locate its gold-standard entry, in under 2 minutes using only file
  naming/organization (no external documentation needed).
- **SC-003**: The Java corpus reaches full agreed vulnerability-class coverage before any Go
  corpus work begins, and the Go corpus reaches full coverage before any Python corpus work
  begins (sequencing verified by corpus completion records, not calendar time).
- **SC-004**: Zero samples in any language corpus are flagged, on review, as containing real
  credentials, real production code, or an actually-exploitable target.
- **SC-005**: A scanner integrator can point an arbitrary SAST scanner at any one language's
  corpus and gold file and get a precision/recall/F1 report from the existing evaluation harness
  without needing corpus-specific code changes.
- **SC-006**: For each language, running a scanner that flags every negative sample as
  vulnerable produces a measurably non-zero false-positive count from the harness — confirming
  negative samples are actually exercised, not just present as inert files.

## Assumptions

- The three language corpora are built in the stated order — Java, then Go, then Python — per
  both the user's stated order and the constitution's incremental-rollout rule; no language's
  work starts before the previous one reaches full agreed coverage.
- The evaluation harness referenced throughout (gold-vs-scanner SARIF comparison, tolerance
  window, precision/recall/F1) already exists per the project constitution and is not being
  rebuilt by this feature — this feature only produces corpus content that harness can consume.
- "Synthetic" means written specifically for this corpus and not copied or adapted from a real
  production codebase, consistent with the constitution's Data & Artifact Standards.
- Each language corpus is stored and versioned inside this repository (not an external dataset
  service), consistent with the corpus being a first-class, reviewable project artifact.
- Additional languages beyond Java, Go, and Python are explicitly out of scope for this feature,
  per the constitution's "one language at a time" rollout rule; more languages are expected to
  follow in later features once this one is complete.
- The CWE Top 25 Most Dangerous Software Weaknesses is the coverage taxonomy for this feature.
  Mapping the same vulnerability classes to MITRE ATT&CK and MITRE ATLAS technique IDs is a
  known, intentional follow-up and is out of scope here — it does not block this feature's
  completion.
- "Full agreed vulnerability-class coverage" (referenced in FR-009, SC-003) means every current
  CWE Top 25 class applicable to that language is represented with its 2-3 sample variants and
  matching negative sample(s), per FR-003 through FR-005.
