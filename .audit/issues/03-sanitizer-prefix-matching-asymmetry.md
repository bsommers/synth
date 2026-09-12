# [bug] Prefix Matching Asymmetry in evaluate_sanitizers.py

## Problem
In `tools/evaluate_sanitizers.py` (lines 69-72), sample paths are anchored only to `corpus/sanitizers/...`. When a scanner is executed inside `corpus/sanitizers` and emits paths relative to its current directory (e.g. `python/type_coercion.py`), the comparator fails to match the prefix, counting zero false positives and reporting an artificial 100% sanitizer resistance score.

## Proposed fix
Normalize sanitizer candidate paths across both repo-relative and suite-relative prefixes:
```python
for sp in sample_paths:
    rel_sp = str(sp.relative_to(REPO_ROOT)).replace("\\", "/")
    rel_sanitizers = str(sp.relative_to(SANITIZER_BASE)).replace("\\", "/")
    if rel_sp in uri_norm or uri_norm.endswith(rel_sp) or uri_norm.endswith(rel_sanitizers):
        category_fps[cat] += 1
```

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
