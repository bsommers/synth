# Feature Specification: PHP 8.x Modern Web Synthetic Vulnerability Corpus

**Feature Branch**: `specs/017-php-corpus`  
**Status**: In Progress  
**Category**: Language Corpus & Web-Discipline  

---

## 1. Executive Summary

Feature 017 introduces the **PHP 8.x Modern Web Synthetic Vulnerability Corpus** (`corpus/php/`) covering all 17 applicable CWE Top 25 vulnerability classes for modern server-side PHP web applications. PHP 8.x provides modern language features including type hints, return types, strict types, match expressions, and standardized library APIs (e.g. PDO, cURL, OpenSSL).

SAST scanners analyzing PHP often rely on naive keyword matching or syntactic regexes (flagging any `query()`, `shell_exec()`, `echo`, or `unserialize()` call). They make two common errors:
1. **False Positives on Disciplined Defensive Idioms**: Flagging safe parameterized PDO queries, shell commands escaped via `escapeshellarg()`, HTML output sanitized with `htmlspecialchars()`, path access restricted via `basename()` and `realpath()`, or structured `json_decode()` deserialization.
2. **False Negatives across Procedural & Module Boundaries**: Failing to follow taint propagation through helper functions or multi-file application modules.

Feature 017 defines PHP's defensive web-discipline boundaries, inter-procedural depth samples, and cross-file modules with full SARIF gold standard verification.

---

## 2. Requirements & User Stories

### User Story 1: Benchmark PHP SAST Scanners
As a security researcher:
I want to benchmark SAST scanners against `corpus/php/`
So that I can evaluate their precision, recall, and F1 score against modern PHP codebases under the identical standard applied to other languages.

### User Story 2: PHP Web False-Positive Discipline Verification
As an AppSec engineer:
I want to test whether scanners over-flag safe, defensive PHP idioms:
- `CWE-089`: PDO parameterization (`prepare()` + `execute()`)
- `CWE-078`: Command argument escaping (`escapeshellarg()`)
- `CWE-079`: HTML contextual encoding (`htmlspecialchars()`)
- `CWE-022`: Path traversal prevention (`basename()` + `realpath()` prefix check)
- `CWE-502`: Safe structured data parsing (`json_decode()` instead of `unserialize()`)
So that I can distinguish scanners with semantic taint tracking from naive signature matchers.

### User Story 3: Depth & Flow Fidelity
As a static analysis developer:
I want PHP depth samples spanning function and file boundaries with full SARIF `codeFlows` tracking
So that I can verify source-to-sink taint propagation across PHP function calls and file inclusions.

### User Story 4: Tooling Integration & Continuous Gating
As a maintainer:
I want automated contract and self-consistency tests for PHP, ensuring deterministic gold generation, marker line-number accuracy, and regression protection.

---

## 3. Success Criteria

1. **SC-001 (Language Parity)**: All 17 applicable CWE Top 25 classes are represented in `corpus/php/cwe-*/`.
2. **SC-002 (Exact Finding Counts)**: Exactly 37 single-function vulnerable variants, 17 baseline negatives, 5 discipline negatives, 9 interprocedural depth samples, and 4 cross-file depth module groups. Total gold findings = **50**.
3. **SC-003 (Deterministic SARIF)**: `tools/generate_gold.py --language php` produces a valid SARIF v2.1.0 document matching pinned SHA-256 ground truth.
4. **SC-004 (Discipline Protection)**: All 5 discipline negative samples verify that naive scanners incur false positive penalties.
5. **SC-005 (Full Test Suite Green)**: All contract and unit tests pass cleanly (`pytest tests/`).
