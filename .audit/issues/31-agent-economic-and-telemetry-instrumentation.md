# [feature] Agent Economic and Telemetry Latency/Cost Instrumentation

## Problem
`tools/run_agent_benchmark.py` does not record wall-clock latency, token usage (prompt, completion, reasoning), or USD cost per run. Evaluators cannot assess the cost-accuracy Pareto frontier of LLM agents vs deterministic SAST.

## Proposed fix
Instrument agent execution trials with `time.perf_counter()` and token counters to output Pareto frontier metrics (F1 vs Cost, F1 vs Latency).

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
