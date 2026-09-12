# [bug] Invalid pass_at_k and pass_all_k Formulation in Agent Driver

## Problem
In `tools/run_agent_benchmark.py:166-169`, `pass_at_k` is computed as `1.0 if any(r["metrics"]["tp"] > 0 for r in runs) else 0.0`. Finding even a single true positive anywhere in the entire benchmark awards a perfect 1.0 score, while `pass_all_k` collapses to 0.0 unless recall is 100% across all runs.

## Proposed fix
Compute standard unbiased Pass@k per finding $i$: $\mathbb{E}[	ext{Pass}@k] = 1 - 
rac{inom{n-c_i}{k}}{inom{n}{k}}$.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
