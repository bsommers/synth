#!/usr/bin/env python3
"""Item Response Theory (Rasch 1-PL IRT) & Item Difficulty Calibration (Issues #50, #51).

Calculates item difficulty parameters, pass-rates with Wilson CIs, scanner/agent ability
estimates, and Infit/Outfit MNSQ quality fit statistics for benchmark samples.
Pure Python standard library.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.stats import wilson_interval


def calculate_pass_rates(matrix: Dict[str, Dict[str, int]]) -> Dict[str, Dict[str, Any]]:
    """Calculates empirical pass rate and Wilson 95% CI for each item across subjects.

    Args:
        matrix: Dict mapping subject_id -> {item_id: score (0 or 1)}
    """
    if not matrix:
        return {}

    subjects = list(matrix.keys())
    n_subjects = len(subjects)
    all_items = set()
    for sub in subjects:
        all_items.update(matrix[sub].keys())

    item_stats = {}
    for item in sorted(all_items):
        scores = [matrix[sub].get(item, 0) for sub in subjects]
        k = sum(scores)
        pass_rate, low, high = wilson_interval(k, n_subjects)
        item_stats[item] = {
            "item_id": item,
            "successes": k,
            "trials": n_subjects,
            "pass_rate": round(pass_rate, 4),
            "ci_95": (round(low, 4), round(high, 4)),
        }
    return item_stats


def rasch_jmle_calibration(
    matrix: Dict[str, Dict[str, int]],
    max_iter: int = 100,
    convergence: float = 1e-4,
    l2_regularization: float = 0.1,
    clip_bounds: Tuple[float, float] = (-4.0, 4.0),
) -> Tuple[Dict[str, float], Dict[str, float], Dict[str, Dict[str, float]]]:
    """Fits a 1-parameter logistic (1-PL) Rasch model using Regularized Joint Maximum Likelihood Estimation (JMLE).

    Employs Firth penalization / L2 ridge regularization and parameter bounding to guarantee
    convergence in the presence of extreme response patterns (0% or 100% pass rates).

    Returns:
        (item_difficulties, subject_abilities, item_fit_stats)
    """
    subjects = list(matrix.keys())
    all_items = sorted({item for sub in subjects for item in matrix[sub].keys()})
    n_subj = len(subjects)
    n_items = len(all_items)

    if n_subj == 0 or n_items == 0:
        return {}, {}, {}

    # Initialize abilities and difficulties via PROX logit approximations (with Firth half-observation prior)
    abilities = {}
    for sub in subjects:
        r = sum(matrix[sub].get(item, 0) for item in all_items)
        r_adj = (r + 0.5) / (n_items + 1.0)
        init_ab = math.log(r_adj / (1.0 - r_adj))
        abilities[sub] = max(clip_bounds[0], min(clip_bounds[1], init_ab))

    difficulties = {}
    for item in all_items:
        k = sum(matrix[sub].get(item, 0) for sub in subjects)
        p_adj = (k + 0.5) / (n_subj + 1.0)
        # Higher difficulty = lower pass rate
        init_diff = math.log((1.0 - p_adj) / p_adj)
        difficulties[item] = max(clip_bounds[0], min(clip_bounds[1], init_diff))

    # Iterative Newton-Raphson regularized JMLE refinement
    for _ in range(max_iter):
        max_delta = 0.0

        # Update subject abilities
        for sub in subjects:
            score = sum(matrix[sub].get(item, 0) for item in all_items)
            theta = abilities[sub]
            exp_p = [
                1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, theta - difficulties[item]))))
                for item in all_items
            ]
            expected_score = sum(exp_p)
            variance = sum(p * (1.0 - p) for p in exp_p)
            denom = variance + l2_regularization
            if denom > 1e-6:
                delta = (score - expected_score - l2_regularization * theta) / denom
                new_theta = max(clip_bounds[0], min(clip_bounds[1], theta + delta))
                max_delta = max(max_delta, abs(new_theta - theta))
                abilities[sub] = new_theta

        # Update item difficulties (anchoring mean difficulty to 0.0)
        for item in all_items:
            k = sum(matrix[sub].get(item, 0) for sub in subjects)
            b = difficulties[item]
            exp_p = [
                1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, abilities[sub] - b))))
                for sub in subjects
            ]
            expected_k = sum(exp_p)
            variance = sum(p * (1.0 - p) for p in exp_p)
            denom = variance + l2_regularization
            if denom > 1e-6:
                delta = (-(k - expected_k) - l2_regularization * b) / denom
                new_b = max(clip_bounds[0], min(clip_bounds[1], b + delta))
                max_delta = max(max_delta, abs(new_b - b))
                difficulties[item] = new_b

        # Center difficulties around 0.0
        mean_b = sum(difficulties.values()) / len(difficulties)
        for item in all_items:
            difficulties[item] = max(clip_bounds[0], min(clip_bounds[1], difficulties[item] - mean_b))
        for sub in subjects:
            abilities[sub] = max(clip_bounds[0], min(clip_bounds[1], abilities[sub] - mean_b))

        if max_delta < convergence:
            break

    # Calculate Infit and Outfit MNSQ fit statistics
    item_fit = {}
    for item in all_items:
        b = difficulties[item]
        outfit_sum = 0.0
        infit_num = 0.0
        infit_denom = 0.0

        for sub in subjects:
            x = matrix[sub].get(item, 0)
            p = 1.0 / (1.0 + math.exp(-(abilities[sub] - b)))
            var = p * (1.0 - p)
            var_clamped = max(var, 1e-6)
            residual = x - p
            std_resid_sq = (residual ** 2) / var_clamped

            outfit_sum += std_resid_sq
            infit_num += residual ** 2
            infit_denom += var

        outfit_mnsq = outfit_sum / n_subj if n_subj > 0 else 1.0
        infit_mnsq = infit_num / infit_denom if infit_denom > 0 else 1.0

        item_fit[item] = {
            "infit_mnsq": round(infit_mnsq, 3),
            "outfit_mnsq": round(outfit_mnsq, 3),
        }

    return (
        {k: round(v, 4) for k, v in difficulties.items()},
        {k: round(v, 4) for k, v in abilities.items()},
        item_fit,
    )


def calibrate_benchmark_items(matrix: Dict[str, Dict[str, int]]) -> Dict[str, Any]:
    """Generates a complete IRT calibration report for benchmark items and scanners."""
    pass_rates = calculate_pass_rates(matrix)
    difficulties, abilities, fit_stats = rasch_jmle_calibration(matrix)

    items_report = []
    for item_id, pr_info in pass_rates.items():
        items_report.append({
            "item_id": item_id,
            "pass_rate": pr_info["pass_rate"],
            "ci_95": pr_info["ci_95"],
            "difficulty_logit": difficulties.get(item_id, 0.0),
            "infit_mnsq": fit_stats.get(item_id, {}).get("infit_mnsq", 1.0),
            "outfit_mnsq": fit_stats.get(item_id, {}).get("outfit_mnsq", 1.0),
        })

    # Sort items by difficulty descending (hardest first)
    items_report.sort(key=lambda x: x["difficulty_logit"], reverse=True)

    return {
        "item_count": len(items_report),
        "subject_count": len(matrix),
        "items": items_report,
        "subjects": abilities,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Rasch IRT Difficulty Calibration for Benchmark Items")
    parser.add_argument("--matrix", required=True, help="Path to JSON file with subject-by-item response matrix")
    parser.add_argument("--out", help="Path to output JSON calibration report")
    args = parser.parse_args()

    in_path = Path(args.matrix)
    if not in_path.is_file():
        print(f"Error: Matrix file does not exist: {args.matrix}", file=sys.stderr)
        return 1

    matrix_data = json.loads(in_path.read_text(encoding="utf-8"))
    report = calibrate_benchmark_items(matrix_data)

    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Calibration report written to {args.out}")
    else:
        print(json.dumps(report, indent=2))

    return 0


if __name__ == "__main__":
    sys.exit(main())
