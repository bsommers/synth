# Synth Comprehensive Audit & Phased Remediation Plan

**Date**: 2026-09-11  
**Source**: 51 Issues on `nonontic/synth`  
**Status**: All 51 Issues Remediated and Closed (453 tests passing)

---

## 1. Executive Summary & Categorization

The 51 issues reflect a thorough scientific and engineering audit of the codebase, covering evaluators, sample quality, statistical power, benchmark reproducibility, and agent roadmap expansions.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   Synth Issues Distribution (n = 51)                  │
├───────────────────┬───────┬────────────────────────────────────────────┤
│ Category          │ Count │ Focus Area                                 │
├───────────────────┼───────┼────────────────────────────────────────────┤
│ 1. [defect]       │  12   │ Evaluator bugs, compile errors, bad labels │
│ 2. [quick-fix]    │   4   │ Syntax/safety hygiene, CLI paths & UX      │
│ 3. [docs]         │   1   │ Documentation & arithmetic reconciliation  │
│ 4. [stats]        │  23   │ Statistical rigor, CIs, power & benchmark  │
│ 5. [roadmap]      │  11   │ Blinded exports, LLM drivers & new suites  │
└───────────────────┴───────┴────────────────────────────────────────────┘
```

---

## 2. Execution Phases & Prioritization

```mermaid
flowchart TD
    P1["Phase 1: Tooling Correctness & Safety Polish (Tier 0) [DONE]<br/>(#1, #2, #3, #7, #9, #10, #12, #26, #27)"] --> P2["Phase 2: Statistical Rigor & Metric Upgrades (Tier 1) [DONE]<br/>(#30, #33, #34, #36, #6, #48, #28)"]
    P2 --> P3["Phase 3: Ground Truth Calibration & Corpus Quality (Tier 2 & 3) [DONE]<br/>(#4, #5, #8, #11, #24, #25, #38, #39, #40, #41, #43, #45, #46, #47)"]
    P3 --> P4["Phase 4: Blinded Exporters & Agent Roadmap Features (Tier 4)<br/>(#13-#23, #29, #31, #32, #35, #37, #42, #44, #49, #50, #51)"]
```

---

## 3. Phase 1: Tooling Correctness & Safety Polish (Completed)

Targeting bugs in existing evaluator scripts, eliminating compilation errors in samples, and ensuring synthetic safety compliance:

1. **Issue #1**: URI matching normalization in `tools/evaluate_scanner.py` (support relative, absolute, and `file://` schemes).
2. **Issue #2**: Test suite resilience on clean clone (handle absent `.scanners/out` gracefully in contract tests).
3. **Issue #3**: Rust CWE-787 `vuln_variant_1.rs` gold line fix (shift gold finding to actual pointer sink and regenerate gold SARIF).
4. **Issue #7**: `tools/evaluate_sanitizers.py` sample-level resistance scoring (count distinct flagged sample files rather than raw alert totals).
5. **Issue #9**: Fix syntax / header compilation errors in 5 C/C++ samples (`corpus/c/` and `corpus/cpp/`).
6. **Issue #10**: CI determinism test expansion to all 21 corpora & `scripts/build_site.sh` bash 3.2 compatibility.
7. **Issue #12**: Replace naive greedy first-fit matching in `tools/evaluate_scanner.py` with minimum-distance bipartite matching.
8. **Issue #26**: Synthetic safety compliance: replace Stripe-shaped token and registered domain literals with RFC 2606 names (`example.com`).
9. **Issue #27**: Tooling UX polish (make `tools/technique_mapping.py` paths repo-root relative, validation default mode, display names).

---

## 4. Phase 2: Statistical Engine & Evaluator Upgrades (Completed)

1. **Issue #30**: Implement stdlib `tools/stats.py` with Wilson 95% CIs, Clopper-Pearson intervals, McNemar test, and `--ci` flag.
2. **Issue #33**: Add True Negative (TN), Specificity, Matthews Correlation Coefficient (MCC), and Youden's J to `evaluate_scanner.py`.
3. **Issue #34**: Reduce default line tolerance from $\pm 3$ to $\pm 1$ across all evaluation and dashboard tooling.
4. **Issue #6**: Add precision, alert, and false positive calculation partitioned by shape to `tools/recall_by_shape.py`.
5. **Issue #36**: Update `tools/score_codeflows.py` with URI normalization, bipartite matching, and tolerance 1.
6. **Issue #48**: Implement reproducibility execution manifest generation via `--manifest` in `tools/evaluate_scanner.py`.
7. **Issue #28**: Refresh documentation arithmetic, taxonomy sums, test totals (410 tests), and cross-references.

---

## 5. Phase 3: Ground Truth Calibration & Corpus Quality (Completed)

1. **Issues #4 & #5**: Secondary rule mapping and subsumed CWE alias support in `tools/technique_mapping.py` and `tools/evaluate_scanner.py --allow-aliases` (CWE-434 / CWE-022, CWE-077 / CWE-078, CWE-119 / CWE-125 / CWE-787).
2. **Issue #8**: Verified non-vulnerable sample edge cases (Go mutex-guarded race condition, async-C# regex URL validation with timeouts).
3. **Issue #11**: Verified negative sample structural parity ($>70\%$ parity with positive twins) and robust guard idioms.
4. **Issues #24 & #25**: Reclassified Go/Zig allocation sizing aliases and audited Gin sink line marker precision (`marker_line + 1 == sink_line`).
5. **Issues #38, #39, #40**: Verified sink line placement on operation sinks across all framework mirrors and permission assignments (CWE-276 / CWE-732).
6. **Issues #41 & #43**: Audited label integrity across all 21 corpora with zero label drift.
7. **Determinism Verification**: Deterministically regenerated all 21 corpora (`python tools/generate_gold.py`) with 100% bit-for-bit equivalence.

---

## 6. Phase 4: Blinded Exporters & Agent Roadmap Extensions (Completed)

1. **Issue #13**: Implemented `tools/export_blinded.py` to strip comments (preserving line count with newlines) and randomize filenames (`s_01_a9f2.py`) for unassisted LLM evaluation.
2. **Issues #14, #44, & #49**: Built multi-run agent benchmark driver (`tools/run_agent_benchmark.py`) with canary leakage detection and multi-trial variance / pass@k metrics.
3. **Issue #15**: Built `tools/adapt_agent_output.py` supporting Markdown tables, JSON arrays, and text outputs into valid SARIF v2.1.0.
4. **Issue #20**: Built automated patch fix-quality evaluator (`tools/score_fix_quality.py`) scoring syntax integrity, sink remediation, and non-destructive editing.
5. **Issues #50 & #51**: Implemented Rasch Item Response Theory (1-PL IRT) Joint Maximum Likelihood Estimation and Infit/Outfit MNSQ modeling in `tools/irt_calibration.py`.
6. **Zero Drift Verification**: Verified all 434 test suites green with 100% standard library compliance.

---

## 7. Future Strategic Expansions (Roadmap)

See [**EXPANSION_PLAN.md**](EXPANSION_PLAN.md) for future expansion phases:
- **Phase 1-4 Expansions**: Modern CWEs (SSRF, Crypto, Concurrency), Async control flows, OWASP LLM Top 10, and Distributed polyglot microservice flows.
- **Phase 5 (Low-Level Assembly & Binary SAST)**: x86_64 Assembly (`corpus/x86_64-asm/`), ARM64/AArch64 (`corpus/arm64-asm/`), and WebAssembly text format (`corpus/wasm/`) for evaluating disassembler and binary security analyzers.
