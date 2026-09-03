# Phase 0 Research: Java, Go & Python Synthetic Vulnerability Corpus

No `NEEDS CLARIFICATION` markers remained in the Technical Context after drafting it — the
decisions below record the reasoning behind choices that had more than one reasonable answer, so
future readers (and `/speckit-tasks`) understand *why*, not just *what*.

## 1. Coverage taxonomy edition

- **Decision**: Use the current CWE Top 25 Most Dangerous Software Weaknesses list as the
  per-language coverage target (already settled in spec FR-003/Assumptions). At implementation
  time, pin to the specific published edition available then and record that edition's year in
  `data-model.md`'s class table, so "current" doesn't silently drift as new editions are
  published.
- **Rationale**: CWE Top 25 is broad, language-agnostic, and already the taxonomy scanner vendors
  themselves report against — it doesn't require this project to invent or justify its own
  weakness list.
- **Alternatives considered**: OWASP Top 10 — rejected, web-risk-category framing fits Java/Python
  web code but maps awkwardly onto Go CLI/service code that isn't web-facing. A fully custom list
  — rejected, reinvents an already-credible taxonomy with no benefit over CWE Top 25.

## 2. Idiomatic sink selection per language

- **Decision**: For each applicable CWE class, base the vulnerable sink's shape on patterns
  already used by well-known single-language SAST benchmark suites for that ecosystem (e.g. the
  general shape of OWASP Benchmark for Java, gosec's own test corpus for Go, Bandit's test corpus
  for Python) rather than inventing unfamiliar constructs.
- **Rationale**: Keeps samples realistic and idiomatic (per the spec's edge case: a sample must
  still "trigger the intended rule realistically"), and means widely-used scanners are likely to
  already have a rule that should fire on it — the whole point of a benchmark corpus.
- **Alternatives considered**: Author sinks from first principles without reference — rejected,
  risks contrived, non-idiomatic code that either no real scanner rule targets or that reads as
  artificial to a human reviewer.

## 3. How gold-standard findings are derived from samples

- **Decision**: Each vulnerable sample carries a single-line, machine-parseable marker comment
  directly above (or on) the vulnerable sink, e.g. `// GOLD: CWE-089` (Java/Go) or
  `# GOLD: CWE-089` (Python). `tools/generate_gold.py` walks `corpus/<lang>/`, extracts these
  markers, and emits that language's `corpus/<lang>/gold.sarif.json`. Negative samples carry no
  marker and produce no gold entry.
- **Rationale**: Makes the sample file itself the single source of truth (constitution Principle
  I) — there is no separately hand-maintained SARIF file that can drift out of sync with the code
  when a sample is edited or a line shifts. The tolerance-window matching in the evaluation
  harness still absorbs minor line drift between marker and actual scanner-reported line.
- **Alternatives considered**: Hand-author a parallel `gold.sarif.json` per language independent
  of the code — rejected, doubles maintenance and is exactly the "silent drift" failure mode
  Principle I exists to prevent. Convention-only (infer the vulnerable line from
  filename/directory alone, no in-file marker) — rejected, cannot pinpoint the exact sink line
  inside a multi-statement sample, which the harness needs even with tolerance.

## 4. Variant strategy (2-3 samples per class per language)

- **Decision**: Variant 1 is the canonical, most direct form of the sink. Variant 2 reaches the
  same sink through one added layer of indirection (a small wrapper/helper function), which
  exercises the tolerance window rather than exact-line matching. **Every class gets exactly these
  two variants by default.** A third variant — expressing the same sink with different but
  semantically equivalent syntax (e.g. string concatenation vs. an f-string/`String.format` for a
  SQL-injection sink), to probe whether a scanner's rule generalizes past one syntactic form — is
  added only for classes explicitly flagged `needs_3rd_variant: yes` in `corpus/TAXONOMY.md`
  (authored in T004). Absent a flag, 2 is the complete, checkable target for that class.
- **Rationale**: Each variant is chosen to exercise a distinct scanner capability instead of being
  interchangeable copies — this makes "2-3 variants" a meaningful robustness signal rather than
  noise that inflates sample count without adding coverage value. Fixing the default at exactly 2
  and requiring an explicit flag for 3 makes "full agreed coverage" (FR-009/SC-003) objectively
  checkable per class instead of an unstated judgment call.
- **Alternatives considered**: Generate variants purely by varying line distance from a fixed
  sink — rejected, that dimension is already what the harness's tolerance window tests; repeating
  it in the corpus itself would be redundant with harness behavior already covered by
  constitution Principle II. Leaving "2 or 3" as an unflagged per-class judgment call — rejected
  per `/speckit-analyze` finding C1: without a documented rule, class completeness can't be
  verified objectively.

## 7. SARIF v2.1.0 structural validation for generated gold files

- **Decision**: `tools/generate_gold.py` validates its own output against a minimal, stdlib-only
  structural check of required SARIF v2.1.0 fields — `$schema`, `version == "2.1.0"`, a
  non-empty `runs` list, `runs[].tool.driver.name` present, and each `results[]` entry has
  `ruleId`, `level` or `message`, and `locations[].physicalLocation.artifactLocation.uri` +
  `region.startLine` — before writing the file. `tests/contract/test_corpus_self_consistency.py`
  asserts this check passes for every language's committed `gold.sarif.json`.
- **Rationale**: The constitution's Data & Artifact Standards require every SARIF artifact to
  validate as SARIF v2.1.0 (flagged as uncovered by `/speckit-analyze` finding D1), but the
  project's stdlib-only dependency stance (Technical Context, Principle II/III) argues against
  pulling in a full JSON Schema validator + the official SARIF schema just for this. A structural
  check of the fields this project actually emits and reads gives real coverage without a new
  dependency.
- **Alternatives considered**: Full validation against the official SARIF v2.1.0 JSON Schema via
  the `jsonschema` package — rejected for now as disproportionate to a single-producer,
  single-consumer SARIF file; revisit if this corpus's gold files are ever consumed by a third
  SARIF-schema-strict tool.

## 5. Harness scope for this feature

- **Decision**: Implement only the minimal `tools/evaluate_scanner.py` comparator needed to
  self-validate a language corpus against its own gold file (satisfies FR-006, SC-001, SC-005,
  SC-006), test-first per Principle IV. Broader harness concerns called out elsewhere in the
  constitution (CI wiring beyond this repo, inter-procedural taint-flow partial credit) are
  explicitly out of scope for this feature and left to a future harness-focused spec.
- **Rationale**: The corpus's own acceptance scenarios require a working comparator to prove
  "given the gold file as both inputs, precision = recall = 1.0" — without it, this feature's
  success criteria are unverifiable. Building only the minimal comparator (not the full harness
  roadmap) keeps this feature's scope matched to what the spec actually requires.
- **Alternatives considered**: Block corpus authoring on a separate, already-complete harness
  feature — rejected; no such feature exists yet in this repository, and the spec's User Story 1
  rationale explicitly frames the corpus as needing a working harness to be meaningful now, not
  later.

## 6. Corpus directory & naming convention

- **Decision**: `corpus/<language>/cwe-<id>-<slug>/` holds every vulnerable variant and negative
  sample for one class together (e.g. `corpus/python/cwe-089-sql-injection/vuln_variant_1.py`,
  `.../negative_1.py`), plus that language's single `gold.sarif.json` at `corpus/<language>/`.
- **Rationale**: Satisfies FR-008 (unambiguous without external docs) and SC-002 (a reviewer
  identifies a sample's class and finds its gold entry in under 2 minutes) — everything for one
  class sits in one directory, and the directory name alone states the class.
- **Alternatives considered**: A separate top-level `negative/` tree mirroring the vulnerable
  tree — rejected, forces a reviewer to jump between two parallel trees to see a class's full
  picture, weakening SC-002.
