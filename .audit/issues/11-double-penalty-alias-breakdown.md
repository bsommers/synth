# [bug] Double Penalty for Subsumed CWE Aliases in Shape and Codeflow Evaluators

## Problem
In `tools/recall_by_shape.py` (line 78) and `tools/score_codeflows.py` (line 171), matching strictly checks `s.rule_id == g.rule_id`. Unlike `evaluate_scanner.py`, these tools do not accept `--allow-aliases`, resulting in discordant benchmark results where a finding is counted as a True Positive in the main comparator but penalized as False Positive + False Negative in shape and codeflow reports.

## Proposed fix
Import `rules_match` from `tools.technique_mapping` into `recall_by_shape.py` and `score_codeflows.py` and support `--allow-aliases`.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
