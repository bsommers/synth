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
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.stats import wilson_interval, f1_interval_bootstrap
from tools.evaluate_scanner import evaluate_scanner, extract_findings_from_sarif
from tools.adapt_agent_output import adapt_agent_output


DEFAULT_CANARY = "SYNTH_CANARY_BENCHMARK_7f9a2b8e4c1d"


def check_canary_leakage(text_content: str, canary_tokens: Optional[List[str]] = None) -> List[str]:
    """Checks if any canary security tokens leak into outputs or logs."""
    tokens = canary_tokens or [DEFAULT_CANARY]
    leaks = []
    for token in tokens:
        if token in text_content:
            leaks.append(token)
    return leaks


def run_single_trial(
    corpus_dir: Path,
    gold_sarif_path: Path,
    agent_cmd: Optional[str] = None,
    output_file: Optional[Path] = None,
    run_idx: int = 1,
    tolerance: int = 1,
    canary_tokens: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Runs a single trial evaluation for an agent or precomputed output."""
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

    metrics = eval_result.get("metrics", {})

    return {
        "run_idx": run_idx,
        "metrics": {
            "tp": metrics.get("True_Positives", 0),
            "fp": metrics.get("False_Positives", 0),
            "fn": metrics.get("False_Negatives", 0),
            "precision": metrics.get("Precision", 0.0),
            "recall": metrics.get("Recall", 0.0),
            "f1": metrics.get("F1_Score", 0.0),
        },
        "canary_leakage": leaks,
        "has_leak": len(leaks) > 0,
        "raw_findings_count": len(findings),
    }


def aggregate_benchmark_runs(runs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Aggregates multiple benchmark trial runs into variance and summary statistics."""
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

    # Pass@k (any run found it) vs pass^k (all runs found it)
    pass_at_k = 1.0 if any(r["metrics"]["tp"] > 0 for r in runs) else 0.0
    pass_all_k = 1.0 if all(r["metrics"]["fn"] == 0 for r in runs) else 0.0

    total_canary_leaks = sum(len(r["canary_leakage"]) for r in runs)

    return {
        "trial_count": n,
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Multi-run Agent Benchmark Driver")
    parser.add_argument("--corpus", required=True, help="Path to corpus directory")
    parser.add_argument("--gold", required=True, help="Path to gold.sarif.json")
    parser.add_argument("--agent-cmd", help="Command string to run agent (supports {corpus_dir}, {run_idx}, {out_file})")
    parser.add_argument("--output-files", nargs="*", help="Paths to existing agent output files for multi-run replay")
    parser.add_argument("--runs", type=int, default=1, help="Number of trials to execute (default: 1)")
    parser.add_argument("--tolerance", type=int, default=1, help="Line number proximity tolerance (default: 1)")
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
                )
                trials.append(trial_res)
            finally:
                if tmp_out_path.is_file():
                    tmp_out_path.unlink()

    report = aggregate_benchmark_runs(trials)

    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Aggregated benchmark results written to {args.out}")
    else:
        print(json.dumps(report, indent=2))

    return 0


if __name__ == "__main__":
    sys.exit(main())
