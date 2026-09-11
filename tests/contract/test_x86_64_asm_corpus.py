"""Contract tests for x86_64 Assembly synthetic corpus (Phase 5)."""
import json
from pathlib import Path
import pytest

from tools.generate_gold import generate_gold

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_DIR = REPO_ROOT / "corpus" / "x86_64-asm"


def test_x86_64_asm_self_consistency():
    res = generate_gold(str(CORPUS_DIR))
    assert res["classes_found"] == 4
    assert res["findings_written"] == 10

    gold_path = CORPUS_DIR / "gold.sarif.json"
    assert gold_path.exists()
    doc = json.loads(gold_path.read_text(encoding="utf-8"))
    assert doc["version"] == "2.1.0"
    results = doc["runs"][0]["results"]
    assert len(results) == 10
    rule_ids = {r["ruleId"] for r in results}
    assert "CWE-121" in rule_ids
    assert "CWE-078" in rule_ids
    assert "CWE-190" in rule_ids
    assert "CWE-476" in rule_ids


def test_x86_64_asm_discipline():
    # Negative samples must not contain GOLD markers
    for p in CORPUS_DIR.rglob("negative_*.s"):
        content = p.read_text(encoding="utf-8")
        assert "GOLD:" not in content, f"Negative sample {p} contains GOLD marker"
