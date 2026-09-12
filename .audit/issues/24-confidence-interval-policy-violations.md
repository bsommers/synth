# [task] Confidence Interval Policy Enforcement and Reporting Integration

## Problem
`docs/BENCHMARK_GOVERNANCE.md` mandates Clopper-Pearson exact intervals for $n < 10$. However, `docs/BENCHMARK_REPORT.md` uses Wilson intervals for $n=1$, understating uncertainty by 18.15% ($[0.0000, 0.7935]$ vs exact $[0.0000, 0.9750]$). Additionally, `tools/generate_dashboard.py` and `tools/generate_badges.py` omit confidence intervals entirely.

## Proposed fix
Enforce Clopper-Pearson interval calculation in `tools/irt_calibration.py` and report 95% confidence intervals across all dashboard tables and markdown badges.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
