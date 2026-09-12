import json
import math
import pytest
from pathlib import Path
from tools.irt_calibration import (
    calculate_pass_rates,
    rasch_jmle_calibration,
    calibrate_benchmark_items,
    main,
)


def test_calculate_pass_rates():
    matrix = {
        "scanner_A": {"item_1": 1, "item_2": 1, "item_3": 0},
        "scanner_B": {"item_1": 1, "item_2": 0, "item_3": 0},
        "scanner_C": {"item_1": 1, "item_2": 1, "item_3": 1},
    }
    pr = calculate_pass_rates(matrix)
    assert pr["item_1"]["successes"] == 3
    assert pr["item_1"]["pass_rate"] == 1.0
    assert pr["item_3"]["successes"] == 1
    assert round(pr["item_3"]["pass_rate"], 2) == 0.33


def test_rasch_jmle_calibration():
    matrix = {
        "strong_model": {"easy_item": 1, "medium_item": 1, "hard_item": 1},
        "average_model": {"easy_item": 1, "medium_item": 1, "hard_item": 0},
        "weak_model": {"easy_item": 1, "medium_item": 0, "hard_item": 0},
    }
    diffs, abilities, fit = rasch_jmle_calibration(matrix)

    # Harder item has higher difficulty
    assert diffs["hard_item"] > diffs["easy_item"]
    # Stronger model has higher ability
    assert abilities["strong_model"] > abilities["weak_model"]
    # Fit stats exist
    assert "hard_item" in fit
    assert fit["hard_item"]["infit_mnsq"] >= 0.0
    assert fit["hard_item"]["outfit_mnsq"] >= 0.0


def test_calibrate_benchmark_items():
    matrix = {
        "scanner_A": {"cwe_89": 1, "cwe_79": 1},
        "scanner_B": {"cwe_89": 0, "cwe_79": 1},
    }
    report = calibrate_benchmark_items(matrix)
    assert report["item_count"] == 2
    assert report["subject_count"] == 2
    assert len(report["items"]) == 2
    # First item in sorted list should be the harder one (cwe_89 has fewer passes)
    assert report["items"][0]["item_id"] == "cwe_89"


def test_main_cli(tmp_path: Path, monkeypatch, capsys):
    matrix_file = tmp_path / "matrix.json"
    matrix_file.write_text(
        json.dumps({
            "agent_1": {"vuln_1": 1, "vuln_2": 0},
            "agent_2": {"vuln_1": 1, "vuln_2": 1},
        }),
        encoding="utf-8",
    )
    out_file = tmp_path / "report.json"

    monkeypatch.setattr(
        "sys.argv",
        [
            "irt_calibration.py",
            "--matrix",
            str(matrix_file),
            "--out",
            str(out_file),
        ],
    )
    exit_code = main()
    assert exit_code == 0
    assert out_file.is_file()
    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert data["item_count"] == 2


def test_rasch_jmle_extreme_response_patterns_firth_regularized():
    # Extreme response pattern: all pass, all fail, subject all correct, subject all fail
    matrix = {
        "perfect_subject": {"all_pass_item": 1, "all_fail_item": 1, "split_item": 1},
        "zero_subject": {"all_pass_item": 0, "all_fail_item": 0, "split_item": 0},
        "average_subject": {"all_pass_item": 1, "all_fail_item": 0, "split_item": 1},
    }
    # Regularized JMLE must converge without diverging to inf/nan and stay within [-4.0, 4.0]
    diffs, abilities, fit = rasch_jmle_calibration(matrix, l2_regularization=0.1, clip_bounds=(-4.0, 4.0))

    for item, diff in diffs.items():
        assert not math.isnan(diff)
        assert not math.isinf(diff)
        assert -4.0 <= diff <= 4.0

    for subj, ability in abilities.items():
        assert not math.isnan(ability)
        assert not math.isinf(ability)
        assert -4.0 <= ability <= 4.0

    # all_fail_item should have higher difficulty than all_pass_item
    assert diffs["all_fail_item"] > diffs["all_pass_item"]
    # perfect_subject should have higher ability than zero_subject
    assert abilities["perfect_subject"] > abilities["zero_subject"]

