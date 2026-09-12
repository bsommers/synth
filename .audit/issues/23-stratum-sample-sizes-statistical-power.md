# [task] Stratum Sample Sizes and Statistical Power Deficiencies on Small n

## Problem
Stratified cells $(Language \times CWE \times Shape)$ have $n \le 3$ (with $n=1$ for cross-file and interprocedural shapes). Published claims (e.g., claiming 100% boundary loss in `docs/BENCHMARK_REPORT.md` based on $4/4$ vs $0/1$) have a two-sided Fisher's exact $p = 0.20$ (power 0% at $\alpha = 0.05$). No comparison on $n \le 3$ can achieve statistical significance.

## Proposed fix
Pool results across languages into aggregated shape strata ($N \ge 40$) and explicitly document minimum detectable effect sizes (MDE) in benchmark reports.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
