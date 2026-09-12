### Task 16: Agent Latency, Token, and Economic Cost Telemetry Instrumentation (#82)

**Files:**
- Modify: `tools/run_agent_benchmark.py`
- Modify: `tools/adapt_agent_output.py`
- Test: `tests/unit/test_run_agent_benchmark.py`, `tests/unit/test_adapt_agent_output.py`

**Background & Requirements:**
1. **Latency, Token & Cost Instrumentation in `run_agent_benchmark.py`**:
   - In `run_single_trial` (or equivalent trial execution functions), measure trial wall-clock execution time using `time.perf_counter()`.
   - Parse token usage telemetry (e.g. `prompt_tokens`, `completion_tokens`, `total_tokens`) if provided in agent outputs / adapter outputs or JSON response payloads.
   - Calculate economic cost estimations (e.g. standard per-1k/1M token pricing model or configurable rate) and metrics such as cost-per-true-positive or latency-per-sample.
   - Aggregate latency (mean, median, p95), total tokens consumed, and estimated cost across benchmark runs in summary metrics.
2. **Adapter Telemetry Support in `adapt_agent_output.py`**:
   - Ensure adapters (e.g. Aider, Claude Code, Goose, OpenAI SWE, generic SARIF adapters) capture and pass through execution metadata / telemetry dicts (duration_seconds, prompt_tokens, completion_tokens, cost_usd) when available in the raw logs.
3. **Unit Tests**:
   - Write/update tests in `tests/unit/test_run_agent_benchmark.py` and `tests/unit/test_adapt_agent_output.py` asserting latency tracking, token aggregation, and cost calculation.
4. **Constraints**:
   - Python standard library only for `tools/`.
   - All tests pass with `pytest`.
5. **Commit**: `feat(telemetry): instrument agent benchmark with latency, token usage, and cost tracking (#82)`

**Output Required:**
Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, and test summary.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-16-report.md`
