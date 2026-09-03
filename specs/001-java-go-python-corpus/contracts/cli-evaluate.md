# Contract: `tools/evaluate_scanner.py` CLI

**Consumers**: CI (self-consistency check for this feature), and — per constitution Principle III
— any external scanner integrator (spec SC-005), invoking this without modification.

## Invocation

```text
python tools/evaluate_scanner.py --gold <path> --scanner <path> [--tolerance N]
```

| Argument | Required | Default | Meaning |
|---|---|---|---|
| `--gold` | yes | — | Path to a gold-standard SARIF v2.1.0 file (e.g. `corpus/python/gold.sarif.json`). |
| `--scanner` | yes | — | Path to the scanner-under-test's SARIF v2.1.0 output. For the self-consistency check, this is the *same* file as `--gold`. |
| `--tolerance` | no | `3` | Line-number tolerance window for matching a scanner finding to a gold finding with the same `rule_id` and `uri`. |

## Output (stdout, JSON)

```json
{
  "metrics": {
    "True_Positives": 0,
    "False_Positives": 0,
    "False_Negatives": 0,
    "Precision": 0.0,
    "Recall": 0.0,
    "F1_Score": 0.0
  },
  "config": {
    "Line_Tolerance": 3,
    "Total_Ground_Truth": 0,
    "Total_Scanner_Alerts": 0
  }
}
```

Matching rule (constitution Principle I/II): a scanner finding matches an unmatched gold finding
when `rule_id` and `uri` are equal and `abs(scanner.start_line - gold.start_line) <= tolerance`;
each gold finding matches at most one scanner finding.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Ran successfully; see `metrics` for the result (a low score is not itself an error). |
| `1` | `--gold` or `--scanner` path does not exist, or a file fails SARIF v2.1.0 parsing. |

## Self-consistency guarantee this feature relies on

For any completed `LanguageCorpus`, running:

```text
python tools/evaluate_scanner.py --gold corpus/<lang>/gold.sarif.json \
                                  --scanner corpus/<lang>/gold.sarif.json
```

MUST report `True_Positives == Total_Ground_Truth`, `False_Positives == 0`,
`False_Negatives == 0`, `Precision == 1.0`, `Recall == 1.0` — this is FR-006/SC-001, and is what
`tests/contract/test_corpus_self_consistency.py` asserts per language.
