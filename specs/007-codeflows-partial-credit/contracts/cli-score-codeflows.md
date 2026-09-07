# Contract: `tools/score_codeflows.py` CLI

**Consumers**: benchmark maintainers comparing scanners' inter-procedural/cross-file taint-tracing
fidelity; CI, for the self-consistency check this feature relies on (gold-vs-gold run).

## Invocation

```text
python tools/score_codeflows.py --gold <path> --scanner <path> [--tolerance N]
```

| Argument | Required | Default | Meaning |
|---|---|---|---|
| `--gold` | yes | — | Path to a gold-standard SARIF v2.1.0 file, e.g. `corpus/python/gold.sarif.json`. |
| `--scanner` | yes | — | Path to the scanner-under-test's SARIF v2.1.0 output. |
| `--tolerance` | no | `3` | Line-number tolerance window — identical semantics to `evaluate_scanner.py --tolerance`. |

## Output (stdout, JSON)

```json
{
  "flow_fidelity": {
    "by_shape": {
      "interprocedural": {"eligible": 0, "flow_matched": 0, "flow_wrong_source": 0, "no_flow_reported": 0},
      "cross_file": {"eligible": 0, "flow_matched": 0, "flow_wrong_source": 0, "no_flow_reported": 0}
    },
    "by_class": {
      "CWE-089": {
        "interprocedural": {"eligible": 0, "flow_matched": 0, "flow_wrong_source": 0, "no_flow_reported": 0},
        "cross_file": {"eligible": 0, "flow_matched": 0, "flow_wrong_source": 0, "no_flow_reported": 0}
      }
    },
    "overall": {"eligible": 0, "flow_matched": 0, "flow_wrong_source": 0, "no_flow_reported": 0}
  },
  "by_technique": {
    "T1190": {"True_Positives": 0, "False_Positives": 0, "False_Negatives": 0}
  },
  "config": {"Line_Tolerance": 3}
}
```

- `eligible` counts baseline-TP findings on samples with a Gold Flow (data-model.md's "Flow
  Outcome" validation rule) — the denominator flow-fidelity outcomes are computed against.
- A bucket with `eligible == 0` still reports all four keys at `0`, distinguishing "no depth
  samples of this shape in this corpus" from an unreachable state; unlike `recall_by_shape.py`'s
  `recall: null` convention for an *empty* partition, an all-zero flow-fidelity bucket with
  `eligible: 0` communicates the same absence unambiguously without a `null`, since no ratio is
  computed here.
- `by_technique` uses each CWE class's `attck_techniques`/`atlas_techniques` from
  `corpus/TECHNIQUE_MAPPING.md`; a class mapping to multiple technique IDs contributes its TP/FP/FN
  to each. A class with no mapping (`note: none`) is omitted from `by_technique` but still counted
  in `by_class`/`by_shape`.

## Matching rule

Sink identity/matching is identical to `evaluate_scanner.py`'s existing rule (same `rule_id`, same
`uri`, `abs(scanner.line - gold.line) <= tolerance`, each gold finding claimed at most once) —
reproduced in this tool, not imported as executable scoring logic, so this file has no import
dependency on `evaluate_scanner.py`'s matching function (only its pure SARIF-location extraction
helper is reused). Flow Outcome, once a finding is a baseline TP on a Gold-Flow-bearing sample, is
`flow_matched` if any of the scanner's reported `threadFlows` for that result has a first location
matching the Gold Flow's source (same rule: same `uri`, line within tolerance); otherwise
`flow_wrong_source` if any `codeFlows`/`threadFlows` object is present at all; otherwise
`no_flow_reported`.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Ran successfully; see output for the result (a low flow-fidelity score is not itself an error). |
| `1` | `--gold` or `--scanner` path does not exist, or a file fails SARIF v2.1.0 parsing. |

## Guarantee this feature relies on

This tool MUST NOT alter `tools/evaluate_scanner.py`'s output in any way, for any input — it does
not modify, import as a mutable dependency, or shell out to that script; it is entirely additive
and can be deleted without changing any existing benchmark number. Asserted by
`tests/contract/test_evaluate_scanner_unchanged.py` (pins that file's own hash) and by re-running
`evaluate_scanner.py` directly on the same fixtures used to test this tool and diffing its output
against pre-feature output (`tests/contract/test_gold_files_unchanged.py`'s existing pattern,
extended per-language for the codeFlows-bearing gold files).
