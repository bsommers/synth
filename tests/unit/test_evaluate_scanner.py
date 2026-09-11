"""Unit tests for tools.evaluate_scanner (constitution Principle IV: written before
tools/evaluate_scanner.py exists). Per contracts/cli-evaluate.md."""
import json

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

