"""Contract tests for XML External Entity (XXE) & Deserialization companion suite."""
import json
from pathlib import Path
import pytest

from tools.evaluate_scanner import evaluate_scanner
from tools.generate_gold import generate_gold, validate_sarif_structure

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_DIR = REPO_ROOT / "corpus" / "xxe-deserialization"


def test_xxe_deserialization_generation_and_determinism():
    assert CORPUS_DIR.is_dir()

    res = generate_gold(str(CORPUS_DIR))
    assert res["classes_found"] == 3
    assert res["findings_written"] == 11

    gold_path = CORPUS_DIR / "gold.sarif.json"
    assert gold_path.is_file()

    before = gold_path.read_bytes()
    generate_gold(str(CORPUS_DIR))
    after = gold_path.read_bytes()
    assert before == after, "generate_gold must be deterministic"


def test_xxe_deserialization_sarif_structure_and_evaluation():
    gold_path = CORPUS_DIR / "gold.sarif.json"
    doc = json.loads(gold_path.read_text(encoding="utf-8"))

    validate_sarif_structure(doc)

    eval_result = evaluate_scanner(str(gold_path), str(gold_path))
    metrics = eval_result["metrics"]
    assert metrics["Precision"] == 1.0
    assert metrics["Recall"] == 1.0
    assert metrics["True_Positives"] == 11
    assert metrics["False_Positives"] == 0
    assert metrics["False_Negatives"] == 0


def test_xxe_deserialization_rules_and_codeflows():
    gold_path = CORPUS_DIR / "gold.sarif.json"
    doc = json.loads(gold_path.read_text(encoding="utf-8"))
    results = doc["runs"][0]["results"]
    assert len(results) == 11

    rules = {r["ruleId"] for r in results}
    assert rules == {"CWE-502", "CWE-611", "CWE-776"}

    depth_results = [
        r
        for r in results
        if "vuln_interproc_" in r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        or "vuln_crossfile_" in r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
    ]
    assert len(depth_results) == 5
    for dr in depth_results:
        assert "codeFlows" in dr
        tfs = dr["codeFlows"][0]["threadFlows"][0]["locations"]
        assert len(tfs) == 2


def test_xxe_deserialization_negatives_discipline():
    for path in CORPUS_DIR.rglob("*"):
        if not path.is_file() or path.name.endswith(".sarif.json"):
            continue
        if "negative" in path.name or "negative" in str(path.parent):
            text = path.read_text(encoding="utf-8")
            assert "GOLD:" not in text, f"{path} contains unexpected GOLD marker"
            assert "SOURCE:" not in text, f"{path} contains unexpected SOURCE marker"
