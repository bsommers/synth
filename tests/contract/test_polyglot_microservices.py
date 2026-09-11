"""Contract tests for polyglot distributed microservice corpus."""
import json
from pathlib import Path
import pytest

from tools.generate_gold import generate_gold

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_DIR = REPO_ROOT / "corpus" / "polyglot-microservices"


def test_polyglot_microservices_self_consistency():
    res = generate_gold(str(CORPUS_DIR))
    assert res["classes_found"] == 3
    assert res["findings_written"] == 7

    gold_path = CORPUS_DIR / "gold.sarif.json"
    assert gold_path.exists()
    doc = json.loads(gold_path.read_text(encoding="utf-8"))
    assert doc["version"] == "2.1.0"
    results = doc["runs"][0]["results"]
    assert len(results) == 7

    # Check crossfile distributed flow
    crossfile_results = [r for r in results if "vuln_crossfile_1" in r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]]
    assert len(crossfile_results) == 1
    cr = crossfile_results[0]
    assert cr["ruleId"] == "CWE-089"
    assert "codeFlows" in cr
    assert len(cr["codeFlows"][0]["threadFlows"][0]["locations"]) == 2


def test_polyglot_microservices_discipline():
    for p in CORPUS_DIR.rglob("negative_*.py"):
        content = p.read_text(encoding="utf-8")
        assert "GOLD:" not in content, f"Negative sample {p} contains GOLD marker"
