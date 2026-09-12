### Task 11: Unbiased Pass@k Formulation in `tools/run_agent_benchmark.py` (#80)

**Files:**
- Modify: `tools/run_agent_benchmark.py` (lines ~160-180)
- Test: `tests/unit/test_run_agent_benchmark.py`

**Background:**
The current Pass@k metric implementation in `run_agent_benchmark.py` uses a biased formulation — it computes a simple empirical proportion `(num_correct / total_runs)` per gold item and then averages, rather than the unbiased estimator from Chen et al. (2021). The unbiased estimator uses a combinatorial correction:

```
Pass@k = E[1 - C(n-c, k) / C(n, k)]
```
where `n` = total runs, `c` = correct runs, `k` = the k in Pass@k.

This matters for small `n` (e.g. n=5 runs, k=1).

**Requirements:**
1. Read `tools/run_agent_benchmark.py` fully to understand current Pass@k logic.
2. Write failing tests in `tests/unit/test_run_agent_benchmark.py`:
   - `test_pass_at_k_unbiased_formula`: for n=10, c=3, k=1, verify result equals `1 - C(7,1)/C(10,1) = 1 - 7/10 = 0.3`
   - `test_pass_at_k_perfect_score`: n=5, c=5, k=1 → 1.0
   - `test_pass_at_k_zero_correct`: n=5, c=0, k=1 → 0.0
   - `test_pass_at_k_k_exceeds_n_returns_nan_or_zero`: k > n → handle gracefully (return 0.0 or raise)
3. Implement using `math.comb` (Python 3.8+ stdlib):
   ```python
   import math
   
   def pass_at_k(n: int, c: int, k: int) -> float:
       if n - c < k:
           return 1.0
       return 1.0 - math.comb(n - c, k) / math.comb(n, k)
   ```
4. Wire `pass_at_k()` into the existing benchmark run loop replacing the naive proportion.
5. Run `pytest tests/unit/test_run_agent_benchmark.py -q` and verify all pass.
6. Run `pytest tests/ -q` to verify nothing broke.
7. Commit: `fix(agent-driver): implement unbiased per-finding Pass@k formulation (#80)`

**IMPORTANT — Constraints:**
- `tools/` must use Python standard library only — `math.comb` is stdlib

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-11-report.md`
