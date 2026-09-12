"""Unit tests for tools.evaluate_scanner (constitution Principle IV: written before
tools/evaluate_scanner.py exists). Per contracts/cli-evaluate.md."""
import json
import sys

import pytest

from tools.evaluate_scanner import evaluate_scanner


def _sarif(findings):
    """findings: list of (rule_id, uri, start_line) -> a minimal valid SARIF v2.1.0 dict."""
    return {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "test-tool"}},
                "results": [
                    {
                        "ruleId": rule_id,
                        "message": {"text": "test finding"},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": uri},
                                    "region": {"startLine": start_line},
                                }
                            }
                        ],
                    }
                    for rule_id, uri, start_line in findings
                ],
            }
        ],
    }


def _write(tmp_path, name, findings):
    path = tmp_path / name
    path.write_text(json.dumps(_sarif(findings)))
    return str(path)


def test_empty_gold_and_scanner_sets(tmp_path):
    gold = _write(tmp_path, "gold.json", [])
    scanner = _write(tmp_path, "scanner.json", [])

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 0
    assert result["metrics"]["False_Positives"] == 0
    assert result["metrics"]["False_Negatives"] == 0
    assert result["metrics"]["Precision"] == 0.0
    assert result["metrics"]["Recall"] == 0.0
    assert result["metrics"]["F1_Score"] == 0.0
    assert result["config"]["Total_Ground_Truth"] == 0
    assert result["config"]["Total_Scanner_Alerts"] == 0


def test_empty_scanner_with_nonempty_gold_is_all_false_negatives(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-089", "a.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [])

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 0
    assert result["metrics"]["False_Positives"] == 0
    assert result["metrics"]["False_Negatives"] == 1
    assert result["metrics"]["Recall"] == 0.0


def test_duplicate_rule_id_and_uri_pairs_match_one_to_one(tmp_path):
    # Two gold findings with the same rule_id+uri at different lines; two scanner findings
    # at the same lines must match one-to-one, not both to the same gold finding.
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-089", "a.py", 10), ("CWE-089", "a.py", 50)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "a.py", 10), ("CWE-089", "a.py", 50)],
    )

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 2
    assert result["metrics"]["False_Positives"] == 0
    assert result["metrics"]["False_Negatives"] == 0


def test_duplicate_pair_scanner_finding_does_not_double_match_same_gold(tmp_path):
    # One gold finding; two identical scanner findings at the same line must yield exactly
    # one TP and one FP (the gold finding can only be matched once).
    gold = _write(tmp_path, "gold.json", [("CWE-089", "a.py", 10)])
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "a.py", 10), ("CWE-089", "a.py", 10)],
    )

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 1
    assert result["metrics"]["False_Positives"] == 1
    assert result["metrics"]["False_Negatives"] == 0


@pytest.mark.parametrize("offset,expect_match", [(3, True), (4, False)])
def test_tolerance_boundary_is_inclusive(tmp_path, offset, expect_match):
    gold = _write(tmp_path, "gold.json", [("CWE-089", "a.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-089", "a.py", 10 + offset)])

    result = evaluate_scanner(gold, scanner, tolerance=3)

    if expect_match:
        assert result["metrics"]["True_Positives"] == 1
        assert result["metrics"]["False_Positives"] == 0
    else:
        assert result["metrics"]["True_Positives"] == 0
        assert result["metrics"]["False_Positives"] == 1
        assert result["metrics"]["False_Negatives"] == 1


def test_multiple_scanner_findings_competing_for_one_gold_finding(tmp_path):
    # Two scanner findings both within tolerance of the same single gold finding: exactly
    # one must match (TP); the other is a FP, not a second TP.
    gold = _write(tmp_path, "gold.json", [("CWE-089", "a.py", 10)])
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "a.py", 9), ("CWE-089", "a.py", 11)],
    )

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 1
    assert result["metrics"]["False_Positives"] == 1
    assert result["metrics"]["False_Negatives"] == 0


def test_missing_start_line_defaults_and_does_not_crash(tmp_path):
    sarif = _sarif([])
    sarif["runs"][0]["results"] = [
        {
            "ruleId": "CWE-089",
            "message": {"text": "test finding"},
            "locations": [
                {"physicalLocation": {"artifactLocation": {"uri": "a.py"}, "region": {}}}
            ],
        }
    ]
    scanner_path = tmp_path / "scanner.json"
    scanner_path.write_text(json.dumps(sarif))
    gold = _write(tmp_path, "gold.json", [("CWE-089", "a.py", 0)])

    result = evaluate_scanner(gold, str(scanner_path), tolerance=3)

    assert result["metrics"]["True_Positives"] == 1


def test_different_rule_id_at_same_location_does_not_match(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-089", "a.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-078", "a.py", 10)])

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 0
    assert result["metrics"]["False_Positives"] == 1
    assert result["metrics"]["False_Negatives"] == 1


def test_precision_recall_f1_computed_correctly(tmp_path):
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-089", "a.py", 10), ("CWE-078", "b.py", 20)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "a.py", 10), ("CWE-999", "c.py", 99)],
    )

    result = evaluate_scanner(gold, scanner, tolerance=3)

    assert result["metrics"]["True_Positives"] == 1
    assert result["metrics"]["False_Positives"] == 1
    assert result["metrics"]["False_Negatives"] == 1
    assert result["metrics"]["Precision"] == 0.5
    assert result["metrics"]["Recall"] == 0.5
    assert result["metrics"]["F1_Score"] == 0.5


def test_deterministic_repeat_runs_produce_identical_result(tmp_path):
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-089", "b.py", 5), ("CWE-078", "a.py", 20)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "b.py", 6), ("CWE-078", "a.py", 20)],
    )

    result1 = evaluate_scanner(gold, scanner, tolerance=3)
    result2 = evaluate_scanner(gold, scanner, tolerance=3)

    assert result1 == result2


@pytest.mark.parametrize("scan_uri", [
    "corpus/python/cwe-089/vuln_1.py",
    "./corpus/python/cwe-089/vuln_1.py",
    "file:///home/user/synth/corpus/python/cwe-089/vuln_1.py",
    "/home/user/synth/corpus/python/cwe-089/vuln_1.py",
    "cwe-089/vuln_1.py",
])
def test_uri_normalization_matches_various_formats(tmp_path, scan_uri):
    gold = _write(tmp_path, "gold.json", [("CWE-089", "corpus/python/cwe-089/vuln_1.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-089", scan_uri, 10)])

    result = evaluate_scanner(gold, scanner, tolerance=3)
    assert result["metrics"]["True_Positives"] == 1
    assert result["metrics"]["False_Positives"] == 0
    assert result["metrics"]["False_Negatives"] == 0


def test_nearest_distance_matching_resolves_multi_finding_competition(tmp_path):
    # Two gold findings at 10 and 14 in the same file.
    # Two scanner findings at 13 and 10.
    # Nearest matching must pair (10, 10) [dist 0] and (13, 14) [dist 1] -> 2 TPs, not 1 TP / 1 FP.
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-089", "app.py", 10), ("CWE-089", "app.py", 14)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "app.py", 13), ("CWE-089", "app.py", 10)],
    )

    result = evaluate_scanner(gold, scanner, tolerance=3)
    assert result["metrics"]["True_Positives"] == 2
    assert result["metrics"]["False_Positives"] == 0
    assert result["metrics"]["False_Negatives"] == 0


def test_default_tolerance_is_one(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-089", "app.py", 10)])
    scanner_hit = _write(tmp_path, "scanner_hit.json", [("CWE-089", "app.py", 11)])
    scanner_miss = _write(tmp_path, "scanner_miss.json", [("CWE-089", "app.py", 12)])

    hit_res = evaluate_scanner(gold, scanner_hit)
    miss_res = evaluate_scanner(gold, scanner_miss)

    assert hit_res["config"]["Line_Tolerance"] == 1
    assert hit_res["metrics"]["True_Positives"] == 1

    assert miss_res["config"]["Line_Tolerance"] == 1
    assert miss_res["metrics"]["True_Positives"] == 0
    assert miss_res["metrics"]["False_Positives"] == 1


def test_evaluate_scanner_with_ci(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-089", f"file_{i}.py", 10) for i in range(12)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-089", f"file_{i}.py", 10) for i in range(10)])

    res = evaluate_scanner(gold, scanner, include_ci=True)
    assert "confidence_intervals" in res
    ci = res["confidence_intervals"]
    assert "Precision" in ci
    assert "Recall" in ci
    assert "F1_Score" in ci
    assert ci["Recall"]["estimate"] == round(10 / 12, 4)
    assert ci["Recall"]["ci_low"] <= ci["Recall"]["estimate"] <= ci["Recall"]["ci_high"]


def test_evaluate_scanner_with_tn_and_correlation_metrics(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-089", "vuln.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-089", "vuln.py", 10)])

    res = evaluate_scanner(gold, scanner, tn=5)
    metrics = res["metrics"]
    assert metrics["True_Positives"] == 1
    assert metrics["False_Positives"] == 0
    assert metrics["False_Negatives"] == 0
    assert metrics["True_Negatives"] == 5
    assert metrics["Specificity"] == 1.0
    assert metrics["MCC"] == 1.0
    assert metrics["Youdens_J"] == 1.0


def test_create_manifest_and_cli_manifest_flag(tmp_path):
    import subprocess
    gold = _write(tmp_path, "gold.json", [("CWE-089", "app.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-089", "app.py", 10)])
    manifest_file = tmp_path / "manifest.json"

    cmd = [
        sys.executable,
        "-m",
        "tools.evaluate_scanner",
        "--gold",
        gold,
        "--scanner",
        scanner,
        "--manifest",
        str(manifest_file),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert proc.returncode == 0
    assert manifest_file.exists()
    manifest_data = json.loads(manifest_file.read_text())
    assert manifest_data["manifest_version"] == "1.0.0"
    assert manifest_data["results"]["metrics"]["True_Positives"] == 1
    assert "sha256" in manifest_data["inputs"]["gold"]


def test_evaluate_scanner_with_rule_aliases(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-078", "app.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-077", "app.py", 10)])

    res_strict = evaluate_scanner(gold, scanner, allow_aliases=False)
    assert res_strict["metrics"]["True_Positives"] == 0
    assert res_strict["metrics"]["False_Positives"] == 1

    res_alias = evaluate_scanner(gold, scanner, allow_aliases=True)
    assert res_alias["metrics"]["True_Positives"] == 1
    assert res_alias["metrics"]["False_Positives"] == 0


def test_evaluate_scanner_4tier_taxonomy(tmp_path):
    # exact match at line 10, proximate match within tolerance (gold 20, scanner 22)
    # false positive near gold at line 50 (gold 50, scanner 60 > tol 3 -> decoy/near FP)
    # false positive on unrelated line at line 100
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-089", "app.py", 10), ("CWE-089", "app.py", 20), ("CWE-089", "app.py", 50)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [
            ("CWE-089", "app.py", 10),   # Exact match
            ("CWE-089", "app.py", 22),   # Proximate match (dist=2 <= tol=3)
            ("CWE-089", "app.py", 58),   # Decoy sink FP (dist=8 <= 15)
            ("CWE-089", "app.py", 150),  # Unrelated line FP (dist=100 > 15)
        ],
    )

    res = evaluate_scanner(gold, scanner, tolerance=3)
    metrics = res["metrics"]
    assert metrics["True_Positives"] == 2
    assert metrics["Exact_Matches"] == 1
    assert metrics["Proximate_Matches"] == 1
    assert metrics["Decoy_Sink_FPs"] == 1
    assert metrics["Unrelated_Line_FPs"] == 1
    assert metrics["False_Positives"] == 2


def test_evaluate_scanner_macro_recall(tmp_path):
    gold = _write(
        tmp_path,
        "gold.json",
        [
            ("CWE-089", "app1.py", 10),
            ("CWE-089", "app2.py", 10),
            ("CWE-078", "app3.py", 10),
        ],
    )
    # Hits 2 of 2 for CWE-089 (recall 1.0), 0 of 1 for CWE-078 (recall 0.0)
    # Micro recall = 2/3 = 0.6667, Macro recall = (1.0 + 0.0) / 2 = 0.5000
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "app1.py", 10), ("CWE-089", "app2.py", 10)],
    )

    res = evaluate_scanner(gold, scanner, tolerance=1)
    assert res["metrics"]["True_Positives"] == 2
    assert res["metrics"]["Recall"] == round(2 / 3, 4)
    assert res["metrics"]["Macro_Recall"] == 0.5


def test_exact_match_wins_over_alias_match(tmp_path):
    # Scenario 1: Exact match at dist 1 vs alias match at dist 0 for same gold finding
    gold1 = _write(tmp_path, "gold1.json", [("CWE-078", "app.py", 10)])
    scanner1 = _write(
        tmp_path,
        "scanner1.json",
        [("CWE-077", "app.py", 10), ("CWE-078", "app.py", 11)],
    )
    res1 = evaluate_scanner(gold1, scanner1, tolerance=3, allow_aliases=True)
    assert res1["metrics"]["True_Positives"] == 1
    assert res1["metrics"]["False_Positives"] == 1
    assert res1["metrics"]["Exact_Matches"] == 0
    assert res1["metrics"]["Proximate_Matches"] == 1

    # Scenario 2: Two gold findings where alias priority inversion would steal a gold slot
    gold2 = _write(
        tmp_path,
        "gold2.json",
        [("CWE-078", "app.py", 10), ("CWE-077", "app.py", 13)],
    )
    scanner2 = _write(
        tmp_path,
        "scanner2.json",
        [("CWE-077", "app.py", 10), ("CWE-078", "app.py", 9)],
    )
    res2 = evaluate_scanner(gold2, scanner2, tolerance=3, allow_aliases=True)
    assert res2["metrics"]["True_Positives"] == 2
    assert res2["metrics"]["False_Positives"] == 0
    assert res2["metrics"]["False_Negatives"] == 0

    # Scenario 3: Exact match and alias match at identical location competing for one gold
    gold3 = _write(tmp_path, "gold3.json", [("CWE-078", "app.py", 10)])
    scanner3 = _write(
        tmp_path,
        "scanner3.json",
        [("CWE-078", "app.py", 10), ("CWE-077", "app.py", 10)],
    )
    res3 = evaluate_scanner(gold3, scanner3, tolerance=3, allow_aliases=True)
    assert res3["metrics"]["True_Positives"] == 1
    assert res3["metrics"]["False_Positives"] == 1
    assert res3["metrics"]["False_Negatives"] == 0
