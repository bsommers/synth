# Benchmark Governance & Holdout Rotation Policy

This document establishes the scientific governance standards, holdout partition rules, blinded submission procedures, and statistical reporting requirements for the Synth benchmark corpus.

---

## 1. Governance Principles

The Synth benchmark is guided by four foundational scientific principles:
1. **Vendor Neutrality & Open Reproducibility**: All benchmark tooling, evaluation scripts, and public test fixtures are open source under the Apache License 2.0 and rely exclusively on Python standard library dependencies.
2. **Deterministic Evaluation**: Evaluation results must be 100% reproducible across operating systems and execution environments, verified via manifest SHA-256 integrity commitments.
3. **Contamination Resistance**: Benchmark integrity requires active defense against synthetic data memorization, training set leakage, and scanner rule overfitting.
4. **Statistical Rigor**: All published metrics must include exact counts ($k/n$), point estimates, confidence intervals, and cluster-adjusted effective sample sizes.

---

## 2. Private Holdout & Rotation Policy

To evaluate AI security agents and static analysis tools without training set contamination, Synth maintains a partitioned holdout architecture:

```
Synth Benchmark Distribution
├── Public Corpus (80%)
│   ├── Base Synthetic Units (Single-function, Interprocedural, Cross-module)
│   ├── Companion Threat Suites (Adversarial, Prompt-Injection, Stored-Injection, etc.)
│   └── Public Gold SARIF Ground Truth
└── Private Holdout (20%)
    ├── Blinded Variant Suite (Semantically identical ASTs with mutated variable/flow shapes)
    ├── Canary Tokens (Unique canary strings embedded to detect LLM pre-training memorization)
    └── Cryptographic Hash Commitments (Published SHA-256 digest of holdout archive)
```

### 2.1 Cryptographic Hash Commitment
Prior to any public benchmark release or LLM agent evaluation cycle:
1. The private holdout archive is packaged and hashed with SHA-256.
2. The SHA-256 digest is published in the release notes and committed to version control.
3. Third parties can verify post-competition that the holdout test set was uncorrupted and unaltered.

### 2.2 Holdout Rotation Schedule
- **Cadence**: Bi-annual rotation (every 6 months) or following major benchmark milestone versions.
- **Rotation Mechanics**: 50% of the active private holdout is promoted to the public corpus with full explanations, while new synthetic variants generated under the same depth taxonomy are added to the private holdout.
- **Canary Auditing**: All private test cases contain unique UUID-based canary tags (`SYNTH-CANARY-<UUID>`). Any public dataset or model output reflecting these tokens triggers automated contamination flagging via `tools/run_agent_benchmark.py`.

---

## 3. Blinded Third-Party Evaluation Protocol

To ensure fair comparison across commercial, proprietary, and open-source scanners and agents:

### 3.1 Pre-Registration of Capabilities
Before evaluating any scanner against Synth:
1. **Declared Capabilities Matrix**: The scanner maintainer or benchmark operator must pre-register the tool's intended detection scope in `mappings/declared_capabilities.json`.
2. **Scope Enforcement**: Scanners are evaluated across both:
   - **Full Corpus**: Absolute precision, recall, and F1 across all CWE categories.
   - **Declared-Only Subset**: Precision, recall, and F1 restricted to CWE categories the scanner explicitly claims to support.
3. **No Retrospective Cherry-Picking**: Rule exclusions cannot be applied post-run.

### 3.2 Blinded Corpus Submission
For AI code scanners and agents:
- Test cases are processed through `tools/export_blinded.py`, stripping all explanatory comments, CWE references, and source metadata while strictly preserving exact line counts.
- Model outputs are captured via standard SARIF v2.1.0 or normalized using `tools/adapt_agent_output.py`.

---

## 4. Statistical Reporting Standards

All published benchmark reports, papers, and comparisons referencing Synth must adhere to the following reporting standards:

### 4.1 Sample Denominators and Uncertainty
1. **Exact Denominators**: Never report standalone percentages (e.g. `85% precision`). All rates must report $k/n$ (e.g. `85.0% (17/20)`).
2. **95% Confidence Intervals**:
   - Binomial proportions (Precision, Recall, Specificity) must use **Wilson Score intervals** ($n \ge 10$) or **Clopper-Pearson exact intervals** ($n < 10$).
   - F1 scores and composite metrics must report bootstrap percentile confidence intervals.
3. **Cluster-Adjusted Effective Sample Size**:
   - Because variants within the same CWE family share syntactic patterns, calculate design effect $D_{eff} = 1 + (m - 1)\rho$ and effective sample size $N_{eff} = \frac{N}{D_{eff}}$ using `tools/stats.py --effective-n`.

### 4.2 Standard Metric Table Template

| Scanner / Agent | Target Language | N (Nominal) | N (Effective) | True Positives | False Positives | False Negatives | Precision ($k/n$ & 95% CI) | Recall ($k/n$ & 95% CI) | F1 Score (95% CI) | Macro Recall |
|---|---|---|---|---|---|---|---|---|---|---|
| Flowscope | Python | 50 | 28.4 | 30 | 4 | 20 | 0.8824 (30/34, [0.7338, 0.9533]) | 0.6000 (30/50, [0.4618, 0.7239]) | 0.7143 [0.57, 0.82] | 0.6250 |

---

## 5. Artifact Verification & Provenance

Every benchmark run produces a machine-verifiable manifest (`tools.evaluate_scanner --manifest manifest.json`):
```json
{
  "manifest_version": "1.0.0",
  "timestamp": "2026-09-11T18:00:00Z",
  "inputs": {
    "gold": {"path": "corpus/python/gold.sarif.json", "sha256": "..."},
    "scanner": {"path": "runs/flowscope_results.sarif.json", "sha256": "..."}
  },
  "config": {
    "Line_Tolerance": 1,
    "Allow_Aliases": true
  },
  "results": { ... }
}
```
Manifests ensure complete provenance and prevent post-hoc alteration of benchmark results.
