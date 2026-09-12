# [bug] Undetectable Taint Sinks via Empty Stub Functions

## Problem
In `corpus/python/cwe-306-missing-authentication-critical-function/vuln_variant_1.py:7` and across C, Go, and CPP variants for CWE-306, CWE-352, and CWE-862, sensitive business logic operations call empty stub functions (e.g. `def reset_all_passwords(): pass`). Sound static analyzers with taint flow models cannot detect any side effects or vulnerability in an empty function.

## Proposed fix
Implement minimal side effects (e.g. database updates or file mutations) inside sensitive helper functions.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
