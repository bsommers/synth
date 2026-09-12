# [bug] Gold Marker Alignment on Variable Assignment in Polyglot Suite

## Problem
In `corpus/polyglot-microservices/cwe-022-path-traversal/vuln_variant_1.py:5`, the `// GOLD` marker is placed before `target = os.path.join(...)` rather than before `open(target, "rb")` at line 7, creating an offset discrepancy with standard CWE-022 sink definitions.

## Proposed fix
Align the marker directly before the `open()` call sink.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
