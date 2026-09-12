# [bug] Relative URI Shape Misattribution and Negative FPs in recall_by_shape.py

## Problem
In `tools/recall_by_shape.py` (lines 32-41, 99-120), scanner alert shapes are categorized by their raw URI before matching. When a scanner outputs relative basenames (e.g., `main.c`), the URI defaults to `single_function`. When this finding matches a gold `cross_file` finding, `by_shape["cross_file"]["matched"]` is incremented without incrementing `alerts`, resulting in `alerts = 0, matched = 1, fp = -1`.

## Proposed fix
Inherit the shape category from the matched gold finding during matching:
```python
for s_idx, scan_find in enumerate(scanner_findings):
    if s_idx in matched_scan:
        g_idx = next(g for (d, gl, sl, si, g) in candidates if si == s_idx and g in matched_gold)
        shape = shape_of_uri(gold_findings[g_idx].uri)
    else:
        shape = shape_of_uri(scan_find.uri)
    by_shape[shape]["alerts"] += 1
```

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
