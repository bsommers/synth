# Feature Specification: Advanced Sanitizer & Defensive Guard Matrix

**Feature Branch**: `specs/011-sanitizer-matrix`  
**Status**: In Progress  
**Category**: False Positive Discipline & Sanitizer Evaluation  

---

## 1. Executive Summary

Static analysis scanners frequently produce high false positive rates by relying on AST pattern matching at dangerous sink functions (such as `system()`, `open()`, `eval()`, `exec()`, SQL queries, or network sockets) without modeling upstream state sanitization.

Feature 011 introduces the **Advanced Sanitizer & Defensive Guard Matrix** (`corpus/sanitizers/`). This benchmark suite systematically measures false-positive resistance across 6 canonical defensive idioms across Python, JavaScript, Java, and Go:
1. **Type Coercion & Numeric Casting**: Input is parsed into an integer/float before sink execution.
2. **Allowlist Collection Lookup**: Input is validated against an immutable `Set` or dictionary key allowlist.
3. **Strict Anchored Regex Guards**: Input is strictly validated with `^[a-zA-Z0-9_-]+$` before reaching the sink.
4. **Filesystem Canonicalization & Prefix Checks**: Paths are resolved to canonical absolute paths and verified to reside inside an allowed directory.
5. **Contextual Encoding & Escaping**: Inputs are neutralized via contextual escaping (HTML entity encoding, SQL parameter binding) before emission.
6. **Constant-Time Cryptographic Verification**: Secret or token values are validated using timing-safe comparison prior to privileged execution.

---

## 2. Invariants & Ground Truth Contract

1. **Zero Gold Standard Findings**: Every sample in `corpus/sanitizers/` is provably safe in context. Ground truth SARIF contains **0 True Positives**.
2. **Mandatory Dangerous Sink Retention**: Every sample **must retain the dangerous sink call**. Removing the sink invalidates the test by trivializing detection.
3. **False Positive Attribution**: Any scanner alert on these samples represents a false positive attributable to blind sink-matching heuristics.

---

## 3. Tooling & Evaluation

- `tools/evaluate_sanitizers.py`: Dedicated CLI evaluator calculating False Positive Resistance scores:
  $$\text{Sanitizer Resistance} = 1.0 - \frac{\text{False Positives}}{\text{Total Sanitizer Samples}}$$
- Integration with `tools/generate_dashboard.py` to display sanitizer resistance rankings across scanners.
