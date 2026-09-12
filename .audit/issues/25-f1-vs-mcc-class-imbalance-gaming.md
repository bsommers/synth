# [task] F1 Score vs MCC Class Imbalance Calibration and Collider Bias Mitigation

## Problem
Due to ~67% positive class prevalence, a naive scanner emitting alerts on every sample line achieves $F_1 = 0.8065$, outperforming real static analyzers despite $MCC = 0.0000$ and $Balanced Accuracy = 0.5000$. Furthermore, filtering on 'detectable classes' introduces collider stratification bias by selecting on post-treatment outcomes.

## Proposed fix
Adopt Matthews Correlation Coefficient (MCC) as the primary leaderboard metric alongside balanced accuracy, and evaluate across the complete unconditioned corpus.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
