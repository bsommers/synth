# Task 11 Implementation Report: Unbiased Pass@k Formulation in `tools/run_agent_benchmark.py` (#80)

- **Status**: DONE
- **Commit SHA**: `88c2b05bda62ad86de1bcf1c55b8cb26b83db034`

## Changes Summary

1. **Unbiased Pass@k Estimator Function (#80)**:
   - Implemented `pass_at_k(n: int, c: int, k: int = 1) -> float` in `tools/run_agent_benchmark.py` using Python stdlib `math.comb`.
   - Formula: $1 - \frac{\binom{n - c}{k}}{\binom{n}{k}}$ (Chen et al., 2021).
   - Gracefully handles boundaries: returns 0.0 when $k > n$, $n \le 0$, $k \le 0$, or $c \le 0$; returns 1.0 when $n - c < k$.

2. **Benchmark Aggregator & CLI Wiring (#80)**:
   - Updated `aggregate_benchmark_runs(runs: List[Dict[str, Any]], k: int = 1)` to replace naive indicator calculation with unbiased combinatorial Pass@k.
   - Evaluates finding-level Pass@k across runs when per-finding dictionary breakdown is available, or run-level successes if only aggregate metrics are present.
   - Populated `"pass_at_k"` and `"pass_all_k"` in the returned aggregation payload.
   - Added `--k` parameter (default: 1) to `main()` CLI parser.

3. **Unit Tests**:
   - `test_pass_at_k_unbiased_formula`: verifies $n=10, c=3, k=1 \implies 0.3$.
   - `test_pass_at_k_perfect_score`: verifies $n=5, c=5, k=1 \implies 1.0$.
   - `test_pass_at_k_zero_correct`: verifies $n=5, c=0, k=1 \implies 0.0$.
   - `test_pass_at_k_k_exceeds_n_returns_nan_or_zero`: verifies $k > n$ returns 0.0 without division by zero.
   - `test_aggregate_benchmark_runs_with_pass_at_k`: verifies multi-trial finding-level Pass@k aggregation.

## Verification Commands & Outputs

```
$ pytest tests/unit/test_run_agent_benchmark.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 9 items

tests/unit/test_run_agent_benchmark.py::test_canary_leakage PASSED       [ 11%]
tests/unit/test_run_agent_benchmark.py::test_aggregate_benchmark_runs PASSED [ 22%]
tests/unit/test_run_agent_benchmark.py::test_single_trial_with_markdown_output PASSED [ 33%]
tests/unit/test_run_agent_benchmark.py::test_main_cli PASSED             [ 44%]
tests/unit/test_run_agent_benchmark.py::test_pass_at_k_unbiased_formula PASSED [ 55%]
tests/unit/test_run_agent_benchmark.py::test_pass_at_k_perfect_score PASSED [ 66%]
tests/unit/test_run_agent_benchmark.py::test_pass_at_k_zero_correct PASSED [ 77%]
tests/unit/test_run_agent_benchmark.py::test_pass_at_k_k_exceeds_n_returns_nan_or_zero PASSED [ 88%]
tests/unit/test_run_agent_benchmark.py::test_aggregate_benchmark_runs_with_pass_at_k PASSED [100%]

============================== 9 passed in 0.02s ===============================

$ pytest tests/unit/ -q
........................................................................ [ 38%]
........................................................................ [ 77%]
..........................................                               [100%]
186 passed in 3.43s
```
