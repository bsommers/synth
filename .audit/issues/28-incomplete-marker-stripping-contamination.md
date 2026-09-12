# [bug] Incomplete Marker Stripping and Giveaway Comment Contamination

## Problem
`tools/export_blinded.py` uses `MARKER_LINE_RE` which only matches line-leading `//` or `#` comments and 3-digit CWEs. It misses block comments (`/* GOLD: ... */`), inline comments (`sink() # GOLD:`), assembly comments (`;`), 4-digit CWEs (e.g. CWE-1333), and descriptive annotations like `# Sanitizer Guard: ...` and `# Dangerous sink: ...`.

## Proposed fix
Use language-aware AST or tokenizer comment stripping and expand regex to match all comment formats and 3-5 digit CWE identifiers.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
