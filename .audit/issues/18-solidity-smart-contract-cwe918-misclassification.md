# [bug] Misclassification of Smart Contract Arbitrary Calls as CWE-918 SSRF

## Problem
In `corpus/solidity/cwe-918-ssrf/vuln_variant_1.sol:7`, arbitrary external contract invocation (`target.call(data)`) is classified as CWE-918 (Server-Side Request Forgery). The EVM has no network stack and cannot forge HTTP requests. The appropriate taxonomy is SWC-112 / CWE-829 (Unsafe Delegatecall / Untrusted External Message Call).

## Proposed fix
Reclassify the Solidity suite under CWE-829 / SWC-112 and update `corpus/TAXONOMY.md`.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
