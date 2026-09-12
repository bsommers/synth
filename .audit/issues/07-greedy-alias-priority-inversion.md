# [bug] Greedy Alias Priority Inversion over Exact CWE Matches in evaluate_scanner.py

## Problem
In `tools/evaluate_scanner.py` (lines 103-112), candidate matches are sorted by `(dist, g_line, s_line, s_idx, g_idx)`. When `--allow-aliases` is enabled, a distance-0 alias match (e.g. CWE-077 matching gold CWE-078) is processed before a distance-1 exact CWE match (CWE-078 matching gold CWE-078). The greedy algorithm consumes the gold finding for the alias match, misrepresenting match classifications and exact match counts.

## Proposed fix
Prioritize exact `ruleId` matches ahead of distance in candidate sorting:
```python
is_exact = (g.rule_id == s.rule_id)
candidates.append((not is_exact, dist, g.start_line, s.start_line, s_idx, g_idx))
candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5]))
```

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
