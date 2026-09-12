"""Unit tests for tools.recall_by_shape (specs/005-interprocedural-depth §8a).

Written before the implementation: this tool computes a metric, so constitution Principle IV's
test-first rule applies to it directly and without argument.

The tool exists because an aggregate recall figure cannot attribute a change to analysis depth —
scanners already benchmarked against this corpus miss most findings for unrelated reasons. Holding
the class set fixed and varying only the depth shape is what makes the comparison mean something."""
import json

import pytest

from tools.evaluate_scanner import evaluate_scanner
from tools.recall_by_shape import SHAPES, recall_by_shape, shape_of_uri


def _sarif(results):
    return {
        "$schema": "https://example.invalid/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "test", "version": "0.1.0"}},
                "results": [
                    {
                        "ruleId": rule_id,
                        "message": {"text": "t"},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": uri},
                                    "region": {"startLine": line},
                                }
                            }
                        ],
                    }
                    for rule_id, uri, line in results
                ],
            }
        ],
    }


def _write(tmp_path, name, results):
    p = tmp_path / name
    p.write_text(json.dumps(_sarif(results)))
    return str(p)


CLASS = "corpus/python/cwe-089-sql-injection"
GOLD_ROWS = [
    ("CWE-089", f"{CLASS}/vuln_variant_1.py", 3),
    ("CWE-089", f"{CLASS}/vuln_variant_2.py", 4),
    ("CWE-089", f"{CLASS}/vuln_interproc_1.py", 6),
    ("CWE-089", f"{CLASS}/vuln_crossfile_1/database.py", 3),
    ("CWE-078", "corpus/python/cwe-078-os-command-injection/vuln_variant_1.py", 3),
]


def test_shape_of_uri_classifies_all_three_shapes():
    assert shape_of_uri(f"{CLASS}/vuln_variant_1.py") == "single_function"
    assert shape_of_uri(f"{CLASS}/vuln_interproc_1.py") == "interprocedural"
    assert shape_of_uri(f"{CLASS}/vuln_crossfile_1/database.py") == "cross_file"
    assert shape_of_uri(f"{CLASS}/vuln_crossfile_1/handler.py") == "cross_file"


def test_single_function_is_the_default_shape():
    """Every sample that existed before feature 005 must classify as single_function."""
    assert shape_of_uri("corpus/rust/cwe-787-out-of-bounds-write/vuln_variant_2.rs") == (
        "single_function"
    )


def test_perfect_scanner_scores_full_recall_on_every_shape(tmp_path):
    gold = _write(tmp_path, "gold.json", GOLD_ROWS)
    result = recall_by_shape(gold, gold)
    for shape in SHAPES:
        assert result["by_shape"][shape]["recall"] == 1.0


def test_single_function_only_scanner_scores_zero_on_depth_shapes(tmp_path):
    """The SC-003 signal: same scanner, same classes, only the depth shape differs."""
    gold = _write(tmp_path, "gold.json", GOLD_ROWS)
    scanner = _write(
        tmp_path,
        "scanner.json",
        [r for r in GOLD_ROWS if "vuln_variant_" in r[1]],
    )

    result = recall_by_shape(gold, scanner)

    assert result["by_shape"]["single_function"]["recall"] == 1.0
    assert result["by_shape"]["interprocedural"]["recall"] == 0.0
    assert result["by_shape"]["cross_file"]["recall"] == 0.0


def test_per_class_breakdown_holds_the_class_set_fixed(tmp_path):
    """Aggregates are confounded by class coverage; the per-class view is what isolates depth."""
    gold = _write(tmp_path, "gold.json", GOLD_ROWS)
    scanner = _write(tmp_path, "scanner.json", [r for r in GOLD_ROWS if "vuln_variant_" in r[1]])

    result = recall_by_shape(gold, scanner)
    cwe089 = result["by_class"]["CWE-089"]

    assert cwe089["single_function"]["gold"] == 2
    assert cwe089["single_function"]["matched"] == 2
    assert cwe089["interprocedural"]["gold"] == 1
    assert cwe089["interprocedural"]["matched"] == 0
    assert cwe089["cross_file"]["gold"] == 1
    assert cwe089["cross_file"]["matched"] == 0


def test_empty_shape_partition_reports_cleanly(tmp_path):
    """A corpus with no depth samples must report null recall, not divide by zero."""
    rows = [r for r in GOLD_ROWS if "vuln_variant_" in r[1]]
    gold = _write(tmp_path, "gold.json", rows)

    result = recall_by_shape(gold, gold)

    assert result["by_shape"]["interprocedural"]["gold"] == 0
    assert result["by_shape"]["interprocedural"]["recall"] is None


def test_totals_reconcile_with_evaluate_scanner(tmp_path):
    """Pins this tool's matching against the baseline comparator so the two cannot drift.
    evaluate_scanner.py is never modified by feature 005, so agreement must be asserted here."""
    gold = _write(tmp_path, "gold.json", GOLD_ROWS)
    scanner = _write(tmp_path, "scanner.json", GOLD_ROWS[:3])

    mine = recall_by_shape(gold, scanner)
    theirs = evaluate_scanner(gold, scanner)

    assert mine["overall"]["matched"] == theirs["metrics"]["True_Positives"]
    assert mine["overall"]["recall"] == theirs["metrics"]["Recall"]


def test_line_tolerance_matches_the_comparators_default(tmp_path):
    """A near-miss inside the tolerance window still counts, exactly as evaluate_scanner does."""
    gold = _write(tmp_path, "gold.json", [("CWE-089", f"{CLASS}/vuln_interproc_1.py", 10)])
    scanner = _write(tmp_path, "scanner.json", [("CWE-089", f"{CLASS}/vuln_interproc_1.py", 11)])

    result = recall_by_shape(gold, scanner)

    assert result["by_shape"]["interprocedural"]["recall"] == 1.0


def test_precision_and_false_positives_by_shape(tmp_path):
    gold = _write(tmp_path, "gold.json", [("CWE-089", f"{CLASS}/vuln_interproc_1.py", 10)])
    scanner = _write(
        tmp_path,
        "scanner.json",
        [
            ("CWE-089", f"{CLASS}/vuln_interproc_1.py", 10),
            ("CWE-089", f"{CLASS}/vuln_interproc_1.py", 50),
        ],
    )

    result = recall_by_shape(gold, scanner)
    interproc = result["by_shape"]["interprocedural"]

    assert interproc["gold"] == 1
    assert interproc["matched"] == 1
    assert interproc["alerts"] == 2
    assert interproc["fp"] == 1
    assert interproc["recall"] == 1.0
    assert interproc["precision"] == 0.5


def test_recall_by_shape_relative_uri_no_negative_fp(tmp_path):
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-089", "corpus/c/cwe-089/vuln_crossfile_1/main.c", 10)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-089", "main.c", 10)],
    )
    res = recall_by_shape(gold, scanner, tolerance=1)
    assert res["by_shape"]["cross_file"]["matched"] == 1
    assert res["by_shape"]["cross_file"]["alerts"] == 1
    assert res["by_shape"]["cross_file"]["fp"] == 0
    assert res["by_shape"]["single_function"]["alerts"] == 0
    assert res["by_shape"]["single_function"]["fp"] == 0


def test_recall_by_shape_allow_aliases(tmp_path):
    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-078", "corpus/c/cwe-078/vuln_crossfile_1/main.c", 10)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-077", "main.c", 10)],
    )
    no_alias = recall_by_shape(gold, scanner, tolerance=1, allow_aliases=False)
    assert no_alias["by_shape"]["cross_file"]["matched"] == 0

    with_alias = recall_by_shape(gold, scanner, tolerance=1, allow_aliases=True)
    assert with_alias["by_shape"]["cross_file"]["matched"] == 1
    assert with_alias["by_shape"]["cross_file"]["alerts"] == 1
    assert with_alias["by_shape"]["cross_file"]["fp"] == 0
    assert with_alias["by_class"]["CWE-078"]["cross_file"]["matched"] == 1
    assert with_alias["by_class"]["CWE-078"]["cross_file"]["fp"] == 0


def test_recall_by_shape_cli_allow_aliases(tmp_path, monkeypatch, capsys):
    from tools.recall_by_shape import main

    gold = _write(
        tmp_path,
        "gold.json",
        [("CWE-078", "corpus/c/cwe-078/vuln_crossfile_1/main.c", 10)],
    )
    scanner = _write(
        tmp_path,
        "scanner.json",
        [("CWE-077", "main.c", 10)],
    )
    monkeypatch.setattr(
        "sys.argv",
        ["recall_by_shape.py", "--gold", gold, "--scanner", scanner, "--allow-aliases"],
    )
    ret = main()
    assert ret == 0
    out = json.loads(capsys.readouterr().out)
    assert out["by_shape"]["cross_file"]["matched"] == 1
    assert out["by_shape"]["cross_file"]["alerts"] == 1
    assert out["by_shape"]["cross_file"]["fp"] == 0


