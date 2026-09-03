# Glossary

Terms, acronyms, and initialisms used across this project's docs, constitution, and Spec Kit
artifacts, alphabetically.

**CI/CD** — Continuous Integration / Continuous Delivery. Automated pipelines that build, test,
and (for CD) deploy code on every change. This project's tests run in CI on every push — see
[`.github/workflows/tests.yml`](../.github/workflows/tests.yml).

**CLI** — Command-Line Interface. Both of this project's tools (`generate_gold.py`,
`evaluate_scanner.py`) are CLIs: invoked with arguments, no GUI, scriptable in a pipeline. See
[Principle III](../.specify/memory/constitution.md#iii-cli-first-pipeline-native).

**Corpus** — the collection of synthetic vulnerable and negative code samples this project
publishes, one per language, organized by vulnerability class. See [CORPUS.md](./CORPUS.md).

**CWE** — Common Weakness Enumeration. A standardized, numbered catalog of software weakness
types (e.g. `CWE-89` = SQL Injection), maintained by [MITRE](https://cwe.mitre.org/). This
project's corpus is organized around CWE IDs, and gold findings use them as their `ruleId`. See
[`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md).

**CWE Top 25** — MITRE and CISA's annually published list of the 25 most dangerous/common
software weaknesses. This corpus targets the 2023 edition — see
[`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md) for the pinned list and per-language coverage.

**F1 (F1 score)** — the harmonic mean of Precision and Recall: `2 × (P × R) / (P + R)`. A single
number summarizing both — useful for comparing scanners, since a scanner can trivially get
perfect Recall (flag everything) or perfect Precision (flag nothing) alone.

**False Negative (FN)** — a real vulnerability (a gold finding) that the scanner did **not**
flag. High FN count = the scanner is missing real issues.

**False Positive (FP)** — something the scanner flagged that isn't actually a vulnerability at
that location (no matching gold finding). High FP count = noisy scanner output, alert fatigue.

**Gold standard / gold file** — the ground-truth SARIF file (`corpus/<language>/gold.sarif.json`)
recording exactly where each real vulnerability lives in the corpus. "Gold" here means
authoritative reference data, not a technology name. See
[Principle I](../.specify/memory/constitution.md#i-gold-standard-supremacy).

**GOLD marker** — the `// GOLD: CWE-089`-style comment this project's samples use to mark a
vulnerable line in source; `generate_gold.py` derives the gold file from these. See
[CORPUS.md](./CORPUS.md#the-gold-marker).

**Negative sample** — a clean/safe code sample with no vulnerability, included alongside each
vulnerability class's vulnerable samples so a scanner's false-positive rate can be measured (see
**SC-006** below), not just its recall.

**Precision** — of everything the scanner flagged, what fraction was actually real:
`TP / (TP + FP)`. Low precision means a scanner drowns real findings in noise.

**Recall** — of everything actually vulnerable, what fraction the scanner caught:
`TP / (TP + FN)`. Low recall means the scanner misses real issues.

**Rule ID** — the identifier a SARIF `result` uses to say *which* rule/weakness type fired (e.g.
`CWE-089`, or a scanner-specific ID like Semgrep's `python.lang.security.audit.eval-detected`).
Matching a scanner's own rule IDs to this corpus's CWE-based ones is not automatic — see
[USING.md's Rule ID alignment note](./USING.md#rule-id-alignment).

**SARIF** — Static Analysis Results Interchange Format. An OASIS-standardized JSON schema
(current version 2.1.0) that static analysis tools use to report findings — file location, rule
ID, message, severity — in a tool-agnostic way. This project reads and writes SARIF v2.1.0
exclusively; see [Principle V](../.specify/memory/constitution.md#v-standards-compliant-explicit-extension).

**SAST** — Static Application Security Testing. Analyzing source code for security weaknesses
without running it (as opposed to DAST, which tests a running application). The scanners this
project benchmarks (Semgrep, Bandit, gosec, and others) are all SAST tools.

**SC-### (Success Criterion)** — a numbered, measurable outcome from the feature spec (e.g.
SC-001, SC-006), used to verify the corpus and harness actually work, not just that code exists.
See [`specs/001-java-go-python-corpus/spec.md`](../specs/001-java-go-python-corpus/spec.md#success-criteria-mandatory).

**Spec Kit** — the structured workflow (`/speckit-specify` → `/speckit-plan` → `/speckit-tasks` →
`/speckit-analyze` → `/speckit-implement`) used to design and build this project's features. See
[DEVELOPMENT.md](./DEVELOPMENT.md#the-spec-kit-workflow).

**Taint flow / taint tracking** — tracking how untrusted ("tainted") data flows from an input
source through a program to a sensitive operation ("sink"). This corpus currently scores only
sink-proximity matching, not full taint-flow tracing — see
[research.md #5](../specs/001-java-go-python-corpus/research.md) for what's deferred.

**Taxonomy** — the classification system a set of vulnerability classes is organized under; in
this project, that's the CWE Top 25 (see **CWE Top 25** above). See
[`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md).

**TDD** — Test-Driven Development. Writing a failing test before the implementation that makes it
pass. Mandatory for this project's scoring logic — see
[Principle IV](../.specify/memory/constitution.md#iv-test-first-for-scoring-logic-non-negotiable).

**Tolerance (line tolerance)** — the number of lines a scanner's reported line can differ from
the gold finding's line and still count as a match (default `3`), since different tools report
slightly different lines for the same real finding (e.g. the call vs. the start of its
statement). See [`contracts/cli-evaluate.md`](../specs/001-java-go-python-corpus/contracts/cli-evaluate.md).

**True Positive (TP)** — a scanner finding that correctly matches a real, gold-annotated
vulnerability (same rule, same file, within line tolerance).

**Variant** — one of the 2-3 differently-shaped vulnerable code samples a class provides (see
[CORPUS.md](./CORPUS.md#directory-layout)) — meant to test whether a scanner's rule generalizes
past one exact syntactic form, not just whether the rule exists at all.
