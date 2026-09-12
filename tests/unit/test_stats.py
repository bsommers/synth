"""Unit tests for tools.stats (Issue #30)."""
import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

from tools.stats import (
    clopper_pearson_interval,
    cluster_effective_n,
    f1_interval_bootstrap,
    fisher_exact,
    macro_average_metrics,
    mcc,
    mcnemar_exact,
    min_attainable_p_fisher,
    newcombe_diff_interval,
    power_two_proportions,
    proportion_interval,
    wilson_interval,
    with_uncertainty,
    youden_j,
    z_for,
    firth_penalized_mle,
)

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


def test_z_for_standard_alpha():
    z95 = z_for(0.05)
    assert abs(z95 - 1.95996) < 1e-4
    z99 = z_for(0.01)
    assert abs(z99 - 2.575829) < 1e-4


def test_wilson_interval_bounds():
    # 5/10
    p, lo, hi = wilson_interval(5, 10, alpha=0.05)
    assert p == 0.5
    assert 0.0 <= lo < p < hi <= 1.0
    assert abs(lo - 0.2366) < 0.01
    assert abs(hi - 0.7634) < 0.01

    # Edge cases: 0/10 and 10/10
    p0, lo0, hi0 = wilson_interval(0, 10, alpha=0.05)
    assert p0 == 0.0
    assert lo0 == 0.0
    assert hi0 > 0.0

    p1, lo1, hi1 = wilson_interval(10, 10, alpha=0.05)
    assert p1 == 1.0
    assert lo1 < 1.0
    assert hi1 == 1.0


def test_clopper_pearson_interval():
    p, lo, hi = clopper_pearson_interval(5, 10, alpha=0.05)
    assert p == 0.5
    assert 0.0 < lo < p < hi < 1.0

    # Strict bounds at extremes
    _, lo0, _ = clopper_pearson_interval(0, 10, alpha=0.05)
    assert lo0 == 0.0
    _, _, hi1 = clopper_pearson_interval(10, 10, alpha=0.05)
    assert hi1 == 1.0


def test_proportion_interval_policy():
    # Below n=10 -> clopper-pearson
    _, _, _, m_small = proportion_interval(2, 5)
    assert m_small == "clopper-pearson"

    # At or above n=10 -> wilson
    _, _, _, m_large = proportion_interval(5, 10)
    assert m_large == "wilson"


def test_mcnemar_exact_symmetry_and_significance():
    # Equal discordance -> p = 1.0
    p_null, n_null, _ = mcnemar_exact(5, 5)
    assert p_null == 1.0
    assert n_null == 10

    # 0 discordance -> p = 1.0
    p_zero, _, _ = mcnemar_exact(0, 0)
    assert p_zero == 1.0

    # Strong discordance -> significant
    p_sig, n_sig, _ = mcnemar_exact(20, 1)
    assert p_sig < 0.001
    assert n_sig == 21


def test_fisher_exact_and_min_p():
    # Perfect separation 10 vs 10
    p = fisher_exact(10, 0, 0, 10)
    assert p < 0.0001

    # Smallest attainable p for n1=2, n2=2 is > 0.05 (demonstrating sample size limits)
    min_p_small = min_attainable_p_fisher(2, 2)
    assert min_p_small > 0.05


def test_mcc_and_youden_j():
    # Perfect classifier
    assert mcc(10, 0, 0, 10) == 1.0
    assert youden_j(10, 0, 0, 10) == 1.0

    # Random / chance classifier
    assert abs(mcc(10, 10, 10, 10)) < 1e-9
    assert abs(youden_j(10, 10, 10, 10)) < 1e-9

    # Inverse classifier
    assert mcc(0, 10, 10, 0) == -1.0
    assert youden_j(0, 10, 10, 0) == -1.0


def test_with_uncertainty_wrapper():
    metrics = {
        "True_Positives": 40,
        "False_Positives": 10,
        "False_Negatives": 10,
    }
    res = with_uncertainty(metrics, level=0.95)
    assert res["level"] == 0.95
    assert "Precision" in res
    assert res["Precision"]["k"] == 40
    assert res["Precision"]["n"] == 50
    assert res["Precision"]["estimate"] == 0.8
    assert res["Precision"]["ci_low"] < 0.8 < res["Precision"]["ci_high"]
    assert res["F1_Score"]["estimate"] == 0.8


def test_cluster_effective_n():
    res = cluster_effective_n(n_nominal=1000, avg_cluster_size=3.0, icc=0.5)
    assert res["n_nominal"] == 1000
    assert res["design_effect"] == 2.0
    assert res["n_effective"] == 500


def test_power_two_proportions():
    res = power_two_proportions(p1=0.60, p2=0.80, n1=100, n2=100, alpha=0.05)
    assert res["p1"] == 0.60
    assert res["p2"] == 0.80
    assert res["power"] > 0.80


def test_macro_average_metrics():
    family_results = {
        "CWE-089": {"Precision": 1.0, "Recall": 0.8, "F1_Score": 0.8889},
        "CWE-078": {"Precision": 0.5, "Recall": 0.4, "F1_Score": 0.4444},
    }
    macro = macro_average_metrics(family_results)
    assert macro["num_families"] == 2
    assert macro["Macro_Precision"] == 0.75
    assert macro["Macro_Recall"] == 0.6
    assert macro["Macro_F1_Score"] == pytest.approx(0.66665, rel=1e-3)


def test_cli_stats_proportions():
    cmd = [sys.executable, "tools/stats.py", "--k", "40", "--n", "50"]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(REPO_ROOT))
    assert proc.returncode == 0
    data = json.loads(proc.stdout)
    assert data["k"] == 40
    assert data["n"] == 50
    assert data["point_estimate"] == 0.8
    assert data["wilson_95_ci"][0] < 0.8 < data["wilson_95_ci"][1]


def test_cli_stats_mcnemar():
    cmd = [sys.executable, "tools/stats.py", "--mcnemar", "15", "2"]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(REPO_ROOT))
    assert proc.returncode == 0
    data = json.loads(proc.stdout)
    assert data["total_discordant"] == 17
    assert data["two_sided_p_value"] < 0.01


def test_cli_stats_effective_n_and_power():
    cmd1 = [sys.executable, "tools/stats.py", "--effective-n", "1000", "3.0", "0.5"]
    proc1 = subprocess.run(cmd1, capture_output=True, text=True, cwd=str(REPO_ROOT))
    assert proc1.returncode == 0
    assert json.loads(proc1.stdout)["n_effective"] == 500

    cmd2 = [sys.executable, "tools/stats.py", "--power", "0.6", "0.8", "100", "100"]
    proc2 = subprocess.run(cmd2, capture_output=True, text=True, cwd=str(REPO_ROOT))
    assert proc2.returncode == 0
    assert json.loads(proc2.stdout)["power"] > 0.80


def test_firth_penalized_mle():
    # 0 successes out of 10 trials - unpenalized log-odds diverges to -inf
    # Firth / L2 penalized MLE produces bounded estimate
    estimate = firth_penalized_mle(k=0, n=10, penalty=0.5)
    assert not math.isinf(estimate)
    assert not math.isnan(estimate)
    assert -5.0 <= estimate <= 0.0

    # 10 successes out of 10 trials
    estimate_all = firth_penalized_mle(k=10, n=10, penalty=0.5)
    assert not math.isinf(estimate_all)
    assert not math.isnan(estimate_all)
    assert 0.0 <= estimate_all <= 5.0


