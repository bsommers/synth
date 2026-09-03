# Real-Scanner Comparison (Case Study)

This is a worked example of [USING](./USING.md) with real, off-the-shelf scanners, run once to
validate that the harness genuinely works against tools it has never seen — not just its own
fixtures. See [GLOSSARY](./GLOSSARY.md) for any unfamiliar terms.

## Setup

Three scanners, installed fresh (none are a dependency of this project):

| Scanner | Version | Language(s) | Native SARIF? |
|---|---|---|---|
| [Semgrep](https://semgrep.dev/) (`p/security-audit` ruleset) | 1.176.0 | Java, Go, Python | Yes |
| [Bandit](https://bandit.readthedocs.io/) | 1.9.4 | Python | No — this version's `-f` flag has no `sarif` choice; converted from its native JSON using `issue_cwe.id` |
| [gosec](https://github.com/securego/gosec) | latest | Go | Yes |

## Required step: explicit rule-ID → CWE remapping

None of these scanners use our gold files' `CWE-###` convention as their SARIF `ruleId` — Semgrep
uses names like `python.lang.security.audit.eval-detected.eval-detected`, gosec uses `G204`,
Bandit uses `B603`. Per
[Principle V](../.specify/memory/constitution.md#v-standards-compliant-explicit-extension) ("any
taxonomy normalization must be explicit, never hardcoded into the matching loop") and
[USING.md's Rule ID alignment note](./USING.md#rule-id-alignment), `evaluate_scanner.py` does
**not** do this remapping for you. Each of these scanners happens to publish CWE metadata
alongside its own rule ID (Semgrep: a `CWE-NNN` tag; gosec: a SARIF rule
`relationships[].target` pointing at the CWE taxonomy; Bandit: a native `issue_cwe.id` field), so
a short explicit script rewrote each result's `ruleId` to the matching `CWE-NNN` before scoring.
Every rule ID mapped cleanly — zero results were dropped for lacking CWE metadata.

## A real, unrelated finding: gosec requires one package per directory

The first `gosec` run against `corpus/go/` returned **zero** results — not because the corpus is
clean, but because `gosec` (like `go build`) requires every `.go` file in a directory to belong
to the same package, and this corpus deliberately gives each sample file its **own** package name
(see [ARCHITECTURE.md](./ARCHITECTURE.md)) to avoid function/type name collisions between
variants. Scanning worked once each file was copied into its own subdirectory for the run. This
is a real, load-bearing limitation of one specific tool's directory model — worth knowing before
you point your own `gosec` install at this repo directly.

## Results

| Scanner | Language | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Semgrep | Python | 3 | 5 | 34 | 0.375 | 0.081 | 0.133 |
| Bandit | Python | 7 | 15 | 30 | 0.318 | 0.189 | 0.237 |
| Semgrep | Go | 2 | 0 | 41 | 1.000 | 0.047 | 0.089 |
| gosec | Go | 5 | 12 | 38 | 0.294 | 0.116 | 0.167 |
| Semgrep | Java | 6 | 1 | 37 | 0.857 | 0.140 | 0.240 |

(Ground truth: 37 findings for Python, 43 for Go, 43 for Java — see
[`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md).)

## How to read this table

| Column | Meaning |
|---|---|
| **TP** (True Positive) | A real vulnerability in the corpus that the scanner correctly flagged |
| **FP** (False Positive) | Something the scanner flagged that wasn't actually a vulnerability there |
| **FN** (False Negative) | A real vulnerability the scanner missed entirely |
| **Precision** | `TP / (TP + FP)` — of everything the scanner *said* was a problem, what fraction actually was |
| **Recall** | `TP / (TP + FN)` — of everything that *is* a problem, what fraction the scanner caught |
| **F1** | The harmonic mean of Precision and Recall — one number balancing both |

Every row is a scanner run against a known-correct answer key (the gold file), so unlike a
real-world scan, we know for certain how many bugs actually exist and where — that certainty is
the entire point of a synthetic corpus.

### Row by row

- **Semgrep on Go — Precision 1.000, Recall 0.047.** It found only 2 things, but both were real
  (perfect precision) — it just barely scratched the surface (43 real issues, it caught 2). This
  is a scanner being extremely cautious: it would rather stay silent than guess wrong.
- **Bandit on Python — Precision 0.318, Recall 0.189.** It flagged 22 things, only 7 were real.
  Nearly 2 out of 3 alerts were noise, and it still only caught about 1 in 5 real bugs — the
  classic "too much noise, not enough signal" profile.
- **gosec on Go — Precision 0.294, Recall 0.116.** Similar story — mostly noise, low catch rate.
- **Semgrep on Java — Precision 0.857, Recall 0.140.** Good precision (6 of 7 alerts were real)
  but still only caught 14% of the real bugs.
- **Semgrep on Python — Precision 0.375, Recall 0.081.** Only 3 of 8 alerts were real, and it
  caught barely 8% of the real bugs — the weakest showing of the five.

### The pattern across all five rows: recall is bad everywhere

None of these scanners cracked 19% recall. That's not a knock on the scanners specifically — it's
what happens when you point a *generic community ruleset* at a corpus that deliberately includes
vulnerability classes no pattern-matcher can see, like "this function deletes an account with no
permission check" (Missing Authorization) or "this endpoint has no CSRF token check." Those
require understanding *intent* — what the code was supposed to do and didn't — not just
recognizing a risky-looking function call. A scanner without a specific rule for "authorization
check" simply cannot flag its absence.

So the low recall is really telling you: **generic scanners are strong on injection-style bugs
(eval, pickle, shell=True) and weak-to-blind on business-logic bugs.** That's a real, useful,
honest finding — exactly what this harness exists to surface. A scanner with custom rules tuned
to an organization's specific authorization patterns would score very differently on the same
corpus.

### Why some false positives aren't just noise

Several negative samples got flagged because
the negative sample differs from its vulnerable counterpart by *adding validation*, not by
removing a risky-looking API call — and syntactic/heuristic scanners often can't see that
difference:

- gosec's `G204` (subprocess with a variable argument) fires on `cwe-078`'s negative sample too,
  even though it uses a fixed argument list with `shell=False` — `G204` can't distinguish that
  from the vulnerable shell-string-concatenation variants.
- gosec's `G304` and `G107` (path/URL from a variable) similarly fire on the `cwe-022` and
  `cwe-918` negative samples, which do canonicalize/allowlist-check before use — the check itself
  is invisible to a purely syntactic rule.

This is exactly the signal [SC-006](../specs/001-java-go-python-corpus/spec.md) (negative samples
must be able to produce a measurable false-positive count) was designed to surface.

## Reproducing this

```bash
python3 -m venv /tmp/scanner-venv && /tmp/scanner-venv/bin/pip install semgrep bandit
go install github.com/securego/gosec/v2/cmd/gosec@latest

/tmp/scanner-venv/bin/semgrep scan --config=p/security-audit --sarif \
  --output=/tmp/semgrep-python.sarif.json corpus/python
# then remap ruleId -> CWE-NNN using each rule's SARIF metadata before running:
python tools/evaluate_scanner.py --gold corpus/python/gold.sarif.json \
                                  --scanner /tmp/semgrep-python.remapped.sarif.json
```

No remapping script ships in `tools/` — deliberately, per Principle V above; write one for your
specific scanner, informed by how *that* scanner exposes CWE metadata.
