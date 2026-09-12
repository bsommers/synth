# [bug] Gold Marker Offset Misalignment on Method Signatures in Java Suite

## Problem
In `corpus/java/cwe-306-missing-authentication-critical-function/vuln_variant_1.java`, `cwe-352`, and `cwe-862`, the `// GOLD` marker is placed above the method declaration, resulting in `startLine` marking the method signature instead of the sensitive action invocation inside the method body.

## Proposed fix
Move the `// GOLD` marker inside the method body directly preceding the sensitive call.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
