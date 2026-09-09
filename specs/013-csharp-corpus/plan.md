# Implementation Plan: C# / .NET Synthetic Vulnerability Corpus

**Branch**: `013-csharp-corpus` | **Date**: 2026-09-09 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/013-csharp-corpus/spec.md`

## Summary

Extend the synthetic vulnerability corpus with C# and modern .NET as the ninth language, per the constitution's language-rollout rule (Java, Go, Python, Rust, Zig, C, C++, and JavaScript already at full coverage).

Key architectural and taxonomic pillars:
1. **Taxonomy Parity & Applicability**: 20 applicable CWE Top 25 classes (same as Java and Go), omitting unmanaged memory corruption classes (`CWE-787`, `CWE-125`, `CWE-416`).
2. **Distinct False-Positive Discipline Axis**: Modern .NET Safe API & Parameterization Discipline (`requires_csharp_safe_api_negative`). Linters and AST scanners often flag string interpolation `$"..."` or process executions on sight. C# negative discipline tests sound API usage across 5 classes (`CWE-089`, `CWE-078`, `CWE-022`, `CWE-502`, `CWE-020`).
3. **Depth & Flow-Fidelity Coverage**: 10 flow-bearing classes with `vuln_interproc_1.cs` (and clean `negative_interproc_1.cs`), plus 4 pilot cross-file sample groups (`vuln_crossfile_1/`, `negative_crossfile_1/` for CWE-089, CWE-078, CWE-022, CWE-094), all annotated with `SOURCE:` markers for SARIF `codeFlows` generation.
4. **Generator & Evaluator Integrity**: `tools/generate_gold.py` adds `csharp` to `--language` choices. `tools/evaluate_scanner.py` remains bit-for-bit unchanged.

Projected Result: 20 applicable classes; 43 single-function vulnerable variants; 10 interprocedural depth variants; 4 cross-file depth variants (57 total findings in `corpus/csharp/gold.sarif.json`); 25 single-function negative samples; 10 interprocedural negative samples; 4 cross-file negative groups.

## Technical Context

**Language/Version**: Modern C# (C# 10+) for sample source files (`.cs`). Python 3.11+ stdlib for tooling.  
**Primary Dependencies**: None (stdlib only for tooling; standard .NET BCL idioms for corpus samples).  
**Testing**: `pytest` running `tests/unit/` and `tests/contract/`.  
**Target Platform**: Linux / CI runner.  
**Constraints**:
- Every sample self-contained (no external network, no real credentials).
- Evaluator `tools/evaluate_scanner.py` immutable.

## Constitution Check

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | `corpus/csharp/gold.sarif.json` derived strictly from in-source `GOLD:` and `SOURCE:` markers via `tools/generate_gold.py`. | PASS |
| II. Deterministic, Reproducible Comparison | Output order and SARIF structure completely deterministic. | PASS |
| III. CLI-First, Pipeline-Native | `tools/generate_gold.py --language csharp` operates cleanly via standard CLI. | PASS |
| IV. Test-First for Scoring Logic | Evaluator is untouched; self-consistency contract test parameterized for C#; new Safe API discipline contract test added. | PASS |
| V. Standards-Compliant, Explicit Extension | Emits valid SARIF v2.1.0 with standard `codeFlows` / `threadFlows`. | PASS |
| Corpus Scope & Language Rollout | Follows sequential language rollout discipline as ninth language. | PASS |
