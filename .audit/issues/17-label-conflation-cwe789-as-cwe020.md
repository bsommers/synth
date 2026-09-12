# [bug] Label Conflation: Uncontrolled Memory Allocation (CWE-789) Labeled as CWE-020

## Problem
In `corpus/python/cwe-020-improper-input-validation/vuln_variant_1.py` and its C, Go, and Java twins, the vulnerability is unbounded buffer/memory allocation based on an unverified user-supplied integer. This specifically represents CWE-789 (Memory Allocation without Limits on Size), but is labeled under the generic parent CWE-020 (Improper Input Validation), causing false negatives for scanners reporting CWE-789.

## Proposed fix
Re-map or alias CWE-020 samples to CWE-789 in `corpus/TAXONOMY.md` or provide protocol/data format validation tests for pure CWE-020.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
