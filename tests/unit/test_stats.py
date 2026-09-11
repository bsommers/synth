"""Unit tests for tools.stats (Issue #30)."""
import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

from tools.stats import (
    clopper_pearson_interval,
    f1_interval_bootstrap,
    fisher_exact,
    mcc,
    mcnemar_exact,
    min_attainable_p_fisher,
    newcombe_diff_interval,
    proportion_interval,
    wilson_interval,
    with_uncertainty,
    youden_j,
    z_for,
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
