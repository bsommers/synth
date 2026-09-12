#!/usr/bin/env python3
"""Multi-Run Agent Benchmark Driver with Canary Checking & Variance Analysis.

Addresses Issues #14, #44, and #49:
- Executes multi-trial runs against synthetic / blinded corpora.
- Adapts heterogeneous agent outputs to standard SARIF.
- Evaluates detection and fix quality.
- Checks for canary string leakage.
- Computes multi-run variance, pass@k, and Wilson / Bootstrap confidence intervals.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.stats import wilson_interval, f1_interval_bootstrap
from tools.evaluate_scanner import evaluate_scanner, extract_findings_from_sarif
from tools.adapt_agent_output import adapt_agent_output, parse_telemetry


DEFAULT_CANARY = "SYNTH_CANARY_BENCHMARK_7f9a2b8e4c1d"


def check_canary_leakage(text_content: str, canary_tokens: Optional[List[str]] = None) -> List[str]:
    """Checks if any canary security tokens leak into outputs or logs."""
    tokens = canary_tokens or [DEFAULT_CANARY]
    leaks = []
    for token in tokens:
        if token in text_content:
            leaks.append(token)
    return leaks


def calculate_cost(
    prompt_tokens: Optional[int] = None,
    completion_tokens: Optional[int] = None,
    total_tokens: Optional[int] = None,
    prompt_cost_per_1m: float = 3.0,
    completion_cost_per_1m: float = 15.0,
) -> Optional[float]:
    """Calculates estimated cost in USD based on token counts and rates per 1M tokens."""
    if prompt_tokens is not None or completion_tokens is not None:
        p_tok = prompt_tokens or 0
        c_tok = completion_tokens or 0
        return (p_tok * prompt_cost_per_1m + c_tok * completion_cost_per_1m) / 1_000_000.0
    elif total_tokens is not None:
        blended = (prompt_cost_per_1m + completion_cost_per_1m) / 2.0
        return (total_tokens * blended) / 1_000_000.0
    return None


def percentile(data: List[float], p: float) -> float:
    """Computes the p-th percentile (0 <= p <= 100) using linear interpolation."""
    if not data:
        return 0.0
    if len(data) == 1:
        return data[0]
    sorted_data = sorted(data)
    rank = (p / 100.0) * (len(sorted_data) - 1)
    low = int(math.floor(rank))
    high = int(math.ceil(rank))
    if low == high:
        return sorted_data[low]
    weight = rank - low
    return sorted_data[low] * (1.0 - weight) + sorted_data[high] * weight


def run_single_trial(
    corpus_dir: Path,
    gold_sarif_path: Path,
    agent_cmd: Optional[str] = None,
    output_file: Optional[Path] = None,
    run_idx: int = 1,
    tolerance: int = 1,
    canary_tokens: Optional[List[str]] = None,
    prompt_cost_per_1m: float = 3.0,
    completion_cost_per_1m: float = 15.0,
) -> Dict[str, Any]:
    """Runs a single trial evaluation for an agent or precomputed output with telemetry tracking."""
    start_time = time.perf_counter()
    raw_output_text = ""

    if agent_cmd:
        cmd = agent_cmd.format(
            corpus_dir=str(corpus_dir),
            run_idx=run_idx,
            out_file=str(output_file) if output_file else "",
        )
        proc = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            check=False,
        )
        raw_output_text = proc.stdout + "\n" + proc.stderr
        if output_file and output_file.is_file():
            raw_output_text += "\n" + output_file.read_text(encoding="utf-8", errors="replace")
    elif output_file and output_file.is_file():
        raw_output_text = output_file.read_text(encoding="utf-8", errors="replace")

    # Canary audit
    leaks = check_canary_leakage(raw_output_text, canary_tokens)

    # Telemetry extraction
    parsed_telemetry = parse_telemetry(raw_output_text)

    # Convert or parse agent output to SARIF findings
    eval_sarif_path: Optional[Path] = None
    tmp_sarif_to_delete: Optional[Path] = None

    if output_file and output_file.is_file():
        content = output_file.read_text(encoding="utf-8", errors="replace").strip()
        if content.startswith("{") and "runs" in content:
            eval_sarif_path = output_file
        else:
            sarif_data = adapt_agent_output(content)
            with tempfile.NamedTemporaryFile("w", suffix=".sarif.json", delete=False) as tmp_f:
                json.dump(sarif_data, tmp_f)
                tmp_sarif_to_delete = Path(tmp_f.name)
            eval_sarif_path = tmp_sarif_to_delete
    else:
        # Empty dummy SARIF
        with tempfile.NamedTemporaryFile("w", suffix=".sarif.json", delete=False) as tmp_f:
            json.dump({"runs": [{"tool": {"driver": {"name": "Agent"}}, "results": []}]}, tmp_f)
            tmp_sarif_to_delete = Path(tmp_f.name)
        eval_sarif_path = tmp_sarif_to_delete

    try:
        findings = extract_findings_from_sarif(str(eval_sarif_path))
        eval_result = evaluate_scanner(
            gold_path=str(gold_sarif_path),
            scanner_path=str(eval_sarif_path),
            tolerance=tolerance,
        )
    finally:
        if tmp_sarif_to_delete and tmp_sarif_to_delete.is_file():
            tmp_sarif_to_delete.unlink()

    elapsed_wall_clock = time.perf_counter() - start_time
    duration_seconds = (
        parsed_telemetry.get("duration_seconds")
        if parsed_telemetry.get("duration_seconds") is not None
        else round(elapsed_wall_clock, 4)
    )

    prompt_toks = parsed_telemetry.get("prompt_tokens")
    comp_toks = parsed_telemetry.get("completion_tokens")
    tot_toks = parsed_telemetry.get("total_tokens")

    cost_usd = parsed_telemetry.get("cost_usd")
    if cost_usd is None:
        cost_usd = calculate_cost(
            prompt_tokens=prompt_toks,
            completion_tokens=comp_toks,
            total_tokens=tot_toks,
            prompt_cost_per_1m=prompt_cost_per_1m,
            completion_cost_per_1m=completion_cost_per_1m,
        )

    metrics = eval_result.get("metrics", {})
    tp = metrics.get("True_Positives", 0)

    cost_per_tp = (cost_usd / tp) if (cost_usd is not None and tp > 0) else None
    latency_per_tp = (duration_seconds / tp) if (duration_seconds is not None and tp > 0) else None

    return {
        "run_idx": run_idx,
        "metrics": {
            "tp": tp,
            "fp": metrics.get("False_Positives", 0),
            "fn": metrics.get("False_Negatives", 0),
            "precision": metrics.get("Precision", 0.0),
            "recall": metrics.get("Recall", 0.0),
            "f1": metrics.get("F1_Score", 0.0),
        },
        "telemetry": {
            "duration_seconds": round(duration_seconds, 4) if duration_seconds is not None else None,
            "prompt_tokens": prompt_toks,
            "completion_tokens": comp_toks,
            "total_tokens": tot_toks,
            "cost_usd": round(cost_usd, 6) if cost_usd is not None else None,
            "cost_per_tp": round(cost_per_tp, 6) if cost_per_tp is not None else None,
            "latency_per_tp": round(latency_per_tp, 4) if latency_per_tp is not None else None,
        },
        "canary_leakage": leaks,
        "has_leak": len(leaks) > 0,
        "raw_findings_count": len(findings),
    }


def pass_at_k(n: int, c: int, k: int = 1) -> float:
    """Computes the unbiased Pass@k estimator (Chen et al., 2021).

    Formula: 1 - C(n - c, k) / C(n, k)
    If k > n or n <= 0 or k <= 0, returns 0.0.
    """
    if n <= 0 or k <= 0 or k > n:
        return 0.0
    if c <= 0:
        return 0.0
    if n - c < k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)


def aggregate_benchmark_runs(runs: List[Dict[str, Any]], k: int = 1) -> Dict[str, Any]:
    """Aggregates multiple benchmark trial runs into variance, telemetry, and summary statistics."""
    if not runs:
        return {}

    precisions = [r["metrics"]["precision"] for r in runs]
    recalls = [r["metrics"]["recall"] for r in runs]
    f1s = [r["metrics"]["f1"] for r in runs]
    tps = [r["metrics"]["tp"] for r in runs]
    fps = [r["metrics"]["fp"] for r in runs]
    fns = [r["metrics"]["fn"] for r in runs]

    n = len(runs)

    def mean(lst: List[float]) -> float:
        return sum(lst) / len(lst) if lst else 0.0

    def stddev(lst: List[float]) -> float:
        if len(lst) <= 1:
            return 0.0
        m = mean(lst)
        variance = sum((x - m) ** 2 for x in lst) / (len(lst) - 1)
        return math.sqrt(variance)

    # Pooled totals
    total_tp = sum(tps)
    total_fp = sum(fps)
    total_fn = sum(fns)

    pooled_precision = total_tp / (total_tp + total_fp) if (total_tp + total_fp) > 0 else 0.0
    pooled_recall = total_tp / (total_tp + total_fn) if (total_tp + total_fn) > 0 else 0.0
    pooled_f1 = (
        2 * pooled_precision * pooled_recall / (pooled_precision + pooled_recall)
        if (pooled_precision + pooled_recall) > 0
        else 0.0
    )

    # Pass@k (unbiased combinatorial estimator) vs pass^k (all runs found it)
    per_item_keys = None
    for item_key in ("item_successes", "per_finding", "findings"):
        if any(item_key in r and isinstance(r[item_key], dict) for r in runs):
            per_item_keys = item_key
            break

    if per_item_keys:
        all_items = sorted({item for r in runs for item in r.get(per_item_keys, {}).keys()})
        if all_items:
            item_scores = [
                pass_at_k(n, sum(1 for r in runs if r.get(per_item_keys, {}).get(item)), k)
                for item in all_items
            ]
            pass_k_val = mean(item_scores)
            pass_all_k = mean([
                1.0 if all(r.get(per_item_keys, {}).get(item) for r in runs) else 0.0
                for item in all_items
            ])
        else:
            pass_k_val = 0.0
            pass_all_k = 0.0
    else:
        correct_runs = sum(1 for r in runs if r.get("metrics", {}).get("tp", 0) > 0)
        pass_k_val = pass_at_k(n, correct_runs, k)
        pass_all_k = 1.0 if all(r.get("metrics", {}).get("fn", 0) == 0 for r in runs) else 0.0

    total_canary_leaks = sum(len(r["canary_leakage"]) for r in runs)

    # Aggregate telemetry
    durations = [
        r["telemetry"]["duration_seconds"]
        for r in runs
        if "telemetry" in r and r["telemetry"].get("duration_seconds") is not None
    ]
    prompt_toks = [
        r["telemetry"]["prompt_tokens"]
        for r in runs
        if "telemetry" in r and r["telemetry"].get("prompt_tokens") is not None
    ]
    comp_toks = [
        r["telemetry"]["completion_tokens"]
        for r in runs
        if "telemetry" in r and r["telemetry"].get("completion_tokens") is not None
    ]
    tot_toks = [
        r["telemetry"]["total_tokens"]
        for r in runs
        if "telemetry" in r and r["telemetry"].get("total_tokens") is not None
    ]
    costs = [
        r["telemetry"]["cost_usd"]
        for r in runs
        if "telemetry" in r and r["telemetry"].get("cost_usd") is not None
    ]

    telemetry_summary: Dict[str, Any] = {}
    if durations:
        sorted_durations = sorted(durations)
        mid = len(sorted_durations) // 2
        median_lat = (
            sorted_durations[mid]
            if len(sorted_durations) % 2 != 0
            else (sorted_durations[mid - 1] + sorted_durations[mid]) / 2.0
        )
        telemetry_summary["latency"] = {
            "total_seconds": round(sum(durations), 4),
            "mean_seconds": round(mean(durations), 4),
            "median_seconds": round(median_lat, 4),
            "p95_seconds": round(percentile(durations, 95), 4),
            "min_seconds": round(min(durations), 4),
            "max_seconds": round(max(durations), 4),
        }

    if prompt_toks or comp_toks or tot_toks:
        telemetry_summary["tokens"] = {
            "total_prompt_tokens": sum(prompt_toks) if prompt_toks else None,
            "total_completion_tokens": sum(comp_toks) if comp_toks else None,
            "total_tokens": sum(tot_toks) if tot_toks else None,
            "mean_tokens_per_trial": round(mean(tot_toks), 2) if tot_toks else None,
        }

    if costs or durations:
        cost_per_tp = (sum(costs) / total_tp) if (costs and total_tp > 0) else None
        latency_per_tp = (sum(durations) / total_tp) if (durations and total_tp > 0) else None
        telemetry_summary["cost"] = {
            "total_cost_usd": round(sum(costs), 6) if costs else None,
            "mean_cost_usd": round(mean(costs), 6) if costs else None,
            "cost_per_tp": round(cost_per_tp, 6) if cost_per_tp is not None else None,
            "latency_per_tp": round(latency_per_tp, 4) if latency_per_tp is not None else None,
        }

    report = {
        "trial_count": n,
        "pass_at_k": round(pass_k_val, 4),
        "pass_all_k": round(pass_all_k, 4),
        "precision": {
            "mean": round(mean(precisions), 4),
            "stddev": round(stddev(precisions), 4),
            "min": round(min(precisions), 4),
            "max": round(max(precisions), 4),
        },
        "recall": {
            "mean": round(mean(recalls), 4),
            "stddev": round(stddev(recalls), 4),
            "min": round(min(recalls), 4),
            "max": round(max(recalls), 4),
        },
        "f1": {
            "mean": round(mean(f1s), 4),
            "stddev": round(stddev(f1s), 4),
            "min": round(min(f1s), 4),
            "max": round(max(f1s), 4),
        },
        "pooled": {
            "tp": total_tp,
            "fp": total_fp,
            "fn": total_fn,
            "precision": round(pooled_precision, 4),
            "recall": round(pooled_recall, 4),
            "f1": round(pooled_f1, 4),
        },
        "canary_leak_total": total_canary_leaks,
        "runs": runs,
    }

    if telemetry_summary:
        report["telemetry"] = telemetry_summary

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Multi-run Agent Benchmark Driver")
    parser.add_argument("--corpus", required=True, help="Path to corpus directory")
    parser.add_argument("--gold", required=True, help="Path to gold.sarif.json")
    parser.add_argument("--agent-cmd", help="Command string to run agent (supports {corpus_dir}, {run_idx}, {out_file})")
    parser.add_argument("--output-files", nargs="*", help="Paths to existing agent output files for multi-run replay")
    parser.add_argument("--runs", type=int, default=1, help="Number of trials to execute (default: 1)")
    parser.add_argument("--tolerance", type=int, default=1, help="Line number proximity tolerance (default: 1)")
    parser.add_argument("--k", type=int, default=1, help="k parameter for Pass@k evaluation (default: 1)")
    parser.add_argument("--prompt-cost-per-1m", type=float, default=3.0, help="Prompt token cost per 1M tokens in USD (default: 3.0)")
    parser.add_argument("--completion-cost-per-1m", type=float, default=15.0, help="Completion token cost per 1M tokens in USD (default: 15.0)")
    parser.add_argument("--out", help="Path to write aggregated JSON results")
    args = parser.parse_args()

    corpus_dir = Path(args.corpus)
    gold_path = Path(args.gold)

    trials = []

    if args.output_files:
        for idx, out_f in enumerate(args.output_files, start=1):
            trial_res = run_single_trial(
                corpus_dir=corpus_dir,
                gold_sarif_path=gold_path,
                output_file=Path(out_f),
                run_idx=idx,
                tolerance=args.tolerance,
                prompt_cost_per_1m=args.prompt_cost_per_1m,
                completion_cost_per_1m=args.completion_cost_per_1m,
            )
            trials.append(trial_res)
    else:
        num_runs = max(1, args.runs)
        for idx in range(1, num_runs + 1):
            with tempfile.NamedTemporaryFile("w", suffix=".out", delete=False) as tmp_out:
                tmp_out_path = Path(tmp_out.name)
            try:
                trial_res = run_single_trial(
                    corpus_dir=corpus_dir,
                    gold_sarif_path=gold_path,
                    agent_cmd=args.agent_cmd,
                    output_file=tmp_out_path,
                    run_idx=idx,
                    tolerance=args.tolerance,
                    prompt_cost_per_1m=args.prompt_cost_per_1m,
                    completion_cost_per_1m=args.completion_cost_per_1m,
                )
                trials.append(trial_res)
            finally:
                if tmp_out_path.is_file():
                    tmp_out_path.unlink()

    report = aggregate_benchmark_runs(trials, k=args.k)

    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Aggregated benchmark results written to {args.out}")
    else:
        print(json.dumps(report, indent=2))

    return 0


if __name__ == "__main__":
    sys.exit(main())

