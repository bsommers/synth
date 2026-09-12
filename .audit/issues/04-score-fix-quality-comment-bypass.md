# [bug] Trivial Gameability and Comment Bypass in score_fix_quality.py

## Problem
In `tools/score_fix_quality.py` (lines 86-105), Step 4 verifies if the vulnerable line was modified using raw string equality (`patched_lines[vulnerable_line - 1] != orig_lines[vulnerable_line - 1]`). An LLM or automated tool can append a harmless `# comment` or trailing whitespace to the sink without fixing the vulnerability and score a perfect 1.0 (`FIX_VALID`). Furthermore, upstream sanitization that leaves the sink untouched receives an invalid 0.25 penalty.

## Proposed fix
Tokenize or AST-parse the sink line to ignore non-semantic changes (comments and formatting), and verify that dataflow/sanitization guards are added upstream or that AST node semantics at the sink change.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
