# [bug] Syntax Error Due to Comments in IaC JSON Manifest

## Problem
In `corpus/iac-supply-chain/cwe-829-untrusted-dependencies/vuln_variant_1.json:6-7`, C-style `// GOLD: CWE-829` comments were placed in a JSON file. RFC 8259 forbids comments in JSON, causing `json.loads` and standard JSON parsers to fail with syntax errors.

## Proposed fix
Convert the comment into a valid JSON property (e.g. `"_comment_gold": "GOLD: CWE-829"`).

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
