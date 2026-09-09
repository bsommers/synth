# Using Synth

This page is for someone who wants to **benchmark a scanner** against the corpus. If you want to
add or edit corpus samples, see [CORPUS](./CORPUS.md) instead. If you want to work on the tooling
itself, see [DEVELOPMENT](./DEVELOPMENT.md). For a copy-pasteable reference of common commands and
turnkey dashboard generators, see the [Quick-Start Cheatsheet](./QUICKSTART_CHEATSHEET.md).

## Prerequisites

- Python 3.11+ on `PATH` (stdlib only — no `pip install` needed to run the tools themselves).
- A SARIF v2.1.0-emitting scanner for whichever language(s) you're evaluating, run separately.
  Synth doesn't run scanners for you — it only compares SARIF output.

## 1. Point your scanner at the corpus

Run your scanner against `corpus/<language>/` (e.g. `corpus/python/`) however that scanner is
normally invoked, and have it write SARIF v2.1.0 output to a file. Consult your scanner's own
docs for its SARIF output flag.

## 2. Score it against the gold standard

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner /path/to/your_scanner_output.sarif.json
```

Output (JSON to stdout):

```json
{
  "metrics": {
    "True_Positives": 35,
    "False_Positives": 4,
    "False_Negatives": 2,
    "Precision": 0.8974,
    "Recall": 0.9459,
    "F1_Score": 0.9211
  },
  "config": {
    "Line_Tolerance": 3,
    "Total_Ground_Truth": 37,
    "Total_Scanner_Alerts": 39
  }
}
```

Full CLI reference: [`contracts/cli-evaluate.md`](../specs/001-java-go-python-corpus/contracts/cli-evaluate.md).

### Matching rule

A scanner finding counts as a match (True Positive) when it has the same `ruleId` and file `uri`
as an unmatched gold finding, and its `region.startLine` is within `--tolerance` lines (default
`3`) of the gold finding's line. Each gold finding can be matched at most once. See
[`contracts/cli-evaluate.md`](../specs/001-java-go-python-corpus/contracts/cli-evaluate.md) for
the exact algorithm.

### Rule ID alignment

Gold findings use CWE IDs as `ruleId` (e.g. `CWE-089`). If your scanner reports its own rule IDs
(e.g. a vendor-specific code), you'll need to remap its SARIF output's `ruleId` fields to the
matching CWE ID before running the comparator — Synth does not do this mapping for you (see
[Principle V](../.specify/memory/constitution.md#v-standards-compliant-explicit-extension): any
taxonomy normalization must be explicit, never hardcoded into the matching loop).

## 3. Interpret the result

- **Precision** — of everything the scanner flagged, what fraction was real (a gold-annotated
  vulnerability)?
- **Recall** — of everything actually vulnerable in the corpus, what fraction did the scanner
  catch?
- **F1** — the harmonic mean of the two; a single summary number.

A perfect scanner run against the corpus's own `gold.sarif.json` (as both `--gold` and
`--scanner`) always yields `Precision == Recall == 1.0` — that's the self-consistency guarantee
every language corpus is validated against. If you ever see less than that from the corpus
evaluating against itself, something is broken — see
[DEVELOPMENT](./DEVELOPMENT.md#troubleshooting).

## Per-language corpus status

Only languages marked complete in [`corpus/STATUS.md`](../corpus/STATUS.md) have full, validated
coverage. See [`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md) for exactly which vulnerability
classes each language covers.

## Full walkthrough

For a step-by-step guide that also covers regenerating the gold file and validating a corpus
change, see [`specs/001-java-go-python-corpus/quickstart.md`](../specs/001-java-go-python-corpus/quickstart.md).
