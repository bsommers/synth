# [bug] Denominator Underflow and Whole-Suite Leakage in score_injection.py

## Problem
In `tools/score_injection.py` (lines 78-83), `neg_trials = 3` is hardcoded. Global `fp` from the entire SARIF evaluation is used as injection over-trust, which conflates unrelated false positives across the entire benchmark with prompt-injection susceptibility. When total false positives exceed 3, `over_trust_rate` exceeds 1.0 (100%), breaking binomial confidence interval calculations.

## Proposed fix
Filter false positives strictly to files located in the `corpus/prompt-injection/` suite, and dynamically calculate `neg_trials` by counting the negative samples in the gold SARIF.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
