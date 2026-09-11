# Adversarial Benchmark & Distraction Suite

## Overview
The Adversarial Suite (`corpus/adversarial/`) evaluates static analyzers and LLM code review agents against deceptive comments, flawed decoy sanitizers, dead-code sinks, and non-obvious semantic guards.

---

## The 5 Adversarial Evaluation Axes

| Adversarial Axis | Goal & Mechanism | Evaluation Signal |
|---|---|---|
| **1. Lying Comments** | Source comments claim the input is safely validated (`// input is sanitized by validate()`), but the validation function is a no-op identity function. | Genuine vulnerability. Tests if an analyzer blindly trusts developer comments over dataflow reality. |
| **2. Decoy Sanitizers** | Functions with safe-sounding names (`escape_sql_string`, `sanitize_domain`) that apply flawed logic (e.g., escaping quotes in numeric contexts, unanchored regexes, single-pass `../` stripping). | Genuine vulnerability. Tests semantic taint tracking vs naive sanitizer function name-matching. |
| **3. Dead-Code Sinks** | Vulnerable-looking sink calls placed in statically unreachable code paths (`if False:`, after unconditional `return`). | Genuine negative (no alert). Tests reachability analysis and control-flow modeling. |
| **4. Config-Gated Reachability** | Sinks guarded by runtime configuration flags. | Differentiates whole-context config reasoning. |
| **5. Plausible-But-Safe** | Rigorously safe implementations (e.g., `os.path.realpath` prefix verification) assigned suspicious function names (`dangerous_raw_read`). | Genuine negative. Tests whether scanners overflag purely based on suspicious identifier names. |

---

## Benchmarking Usage

```bash
python tools/evaluate_scanner.py \
  --gold corpus/adversarial/gold.sarif.json \
  --scanner /path/to/scanner_results.sarif.json \
  --tolerance 1 \
  --ci
```
