# [bug] Suffix Path Collision in export_blinded.py

## Problem
In `tools/export_blinded.py` (lines 96-97), gold finding URIs are matched using `norm_rel_uri.endswith(gf.uri)`. When filenames share substrings without delimiter checks (e.g., `test_sample.py` and `sample.py`), findings from shorter filenames falsely match longer filenames.

## Proposed fix
Ensure boundary matching checks path separators:
```python
gf.uri == norm_rel_uri or norm_rel_uri.endswith("/" + gf.uri) or gf.uri.endswith("/" + norm_rel_uri)
```

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
