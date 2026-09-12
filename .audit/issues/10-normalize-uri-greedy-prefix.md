# [bug] First-Match corpus/ Prefix Collision in normalize_uri

## Problem
In `tools/evaluate_scanner.py` (lines 33-35), `uri.find("corpus/")` matches the first occurrence. If the workspace or checkout directory itself contains `corpus/` in its path (e.g. `/home/user/my_corpus/synth/corpus/python/app.py`), the URI is cut at the outer prefix instead of the repository corpus root.

## Proposed fix
Use `rfind("corpus/")` to anchor to the innermost corpus directory.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
