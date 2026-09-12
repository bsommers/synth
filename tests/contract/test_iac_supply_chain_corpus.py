import json
from pathlib import Path
from tools.generate_gold import generate_gold


def test_iac_supply_chain_corpus_consistency():
    corpus_dir = Path("corpus/iac-supply-chain")
    assert corpus_dir.is_dir()

    res = generate_gold(str(corpus_dir))
    assert res["classes_found"] == 3
    assert res["findings_written"] == 6

    gold_path = corpus_dir / "gold.sarif.json"
    sarif_data = json.loads(gold_path.read_text(encoding="utf-8"))
    results = sarif_data["runs"][0]["results"]
    assert len(results) == 6

    rules = {r["ruleId"] for r in results}
    assert rules == {"CWE-276", "CWE-798", "CWE-829"}

    cwe_829_findings = [
        r for r in results
        if r["ruleId"] == "CWE-829"
        and r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"].endswith("vuln_variant_1.json")
    ]
    assert len(cwe_829_findings) == 1
    assert cwe_829_findings[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == 7


def test_iac_supply_chain_all_json_files_valid():
    corpus_dir = Path("corpus/iac-supply-chain")
    json_files = list(corpus_dir.rglob("*.json"))
    assert len(json_files) >= 2
    for jf in json_files:
        with open(jf, "r", encoding="utf-8") as f:
            data = json.load(f)
            assert isinstance(data, (dict, list))
