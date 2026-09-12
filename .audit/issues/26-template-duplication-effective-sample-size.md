# [task] Template Duplication Accounting (N_eff) and Rasch JMLE Regularization

## Problem
Because identical algorithmic patterns are ported across 12 languages ($
ho \ge 0.60$), the nominal sample size ($N \approx 700$) has an effective sample size $N_{\text{eff}} \approx 92.1$. In `tools/irt_calibration.py`, Joint Maximum Likelihood Estimation (JMLE) with $N_{\text{subjects}} \le 6$ diverges to $\pm\infty$ on extreme items.

## Proposed fix
Report $N_{\text{eff}}$ alongside nominal counts and replace unpenalized JMLE with Firth-penalized or Bayesian IRT estimation.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
