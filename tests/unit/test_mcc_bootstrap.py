"""Cluster-bootstrap MCC interval and corpus-derived true negatives."""
import json

from tools.evaluate_scanner import evaluate_scanner
from tools.stats import mcc, mcc_cluster_bootstrap


def test_bootstrap_is_deterministic_and_brackets_estimate():
    clusters = [(3, 1, 1, 4), (2, 0, 2, 3), (4, 1, 0, 5), (1, 2, 3, 2)]
    a = mcc_cluster_bootstrap(clusters, seed=7)
    assert a == mcc_cluster_bootstrap(clusters, seed=7)
    assert a["estimate"] == round(mcc(10, 4, 6, 14), 4)
    assert -1.0 <= a["ci_low"] <= a["estimate"] <= a["ci_high"] <= 1.0
    assert a["n_clusters"] == 4


def test_bootstrap_single_cluster_is_undefined():
    out = mcc_cluster_bootstrap([(5, 0, 0, 5)])
    assert out["ci_low"] is None and "note" in out


def test_bootstrap_perfect_scanner_has_degenerate_free_tight_interval():
    out = mcc_cluster_bootstrap([(2, 0, 0, 2)] * 5)
    assert out["estimate"] == 1.0 and out["ci_low"] == 1.0 and out["ci_high"] == 1.0
    assert out["degenerate_draws"] == 0


def _sarif(findings):
    return {"version": "2.1.0", "runs": [{"tool": {"driver": {"name": "t"}}, "results": [
        {"ruleId": r, "locations": [{"physicalLocation": {
            "artifactLocation": {"uri": u}, "region": {"startLine": line}}}]}
        for r, u, line in findings]}]}


def _build(tmp_path):
    root = tmp_path / "corpus" / "python"
    for cls in ("cwe-089-sql", "cwe-078-cmd"):
        d = root / cls
        d.mkdir(parents=True)
        (d / "vuln_variant_1.py").write_text("x\n")
        (d / "negative_1.py").write_text("x\n")
    gold = [("CWE-089", "corpus/python/cwe-089-sql/vuln_variant_1.py", 5),
            ("CWE-078", "corpus/python/cwe-078-cmd/vuln_variant_1.py", 5)]
    (root / "gold.sarif.json").write_text(json.dumps(_sarif(gold)))
    return root, gold


def test_auto_tn_counts_clean_negative_files(tmp_path):
    root, gold = _build(tmp_path)
    scan = tmp_path / "scan.json"
    # Finds both bugs, but alerts inside one negative sample.
    scan.write_text(json.dumps(_sarif(gold + [("CWE-089", "corpus/python/cwe-089-sql/negative_1.py", 5)])))
    res = evaluate_scanner(str(root / "gold.sarif.json"), str(scan), include_ci=True, auto_tn=True)
    m = res["metrics"]
    assert (m["True_Positives"], m["False_Positives"], m["True_Negatives"]) == (2, 1, 1)
    ci = res["confidence_intervals"]["MCC"]
    assert ci["n_clusters"] == 2 and ci["estimate"] == m["MCC"]


def test_auto_tn_off_by_default(tmp_path):
    root, gold = _build(tmp_path)
    scan = tmp_path / "scan.json"
    scan.write_text(json.dumps(_sarif(gold)))
    res = evaluate_scanner(str(root / "gold.sarif.json"), str(scan), include_ci=True)
    assert "MCC" not in res["metrics"] and "MCC" not in res["confidence_intervals"]


def test_manual_tn_override_wins(tmp_path):
    root, gold = _build(tmp_path)
    scan = tmp_path / "scan.json"
    scan.write_text(json.dumps(_sarif(gold)))
    res = evaluate_scanner(str(root / "gold.sarif.json"), str(scan), include_ci=True, tn=9, auto_tn=True)
    assert res["metrics"]["True_Negatives"] == 9
    assert "MCC" not in res["confidence_intervals"]
