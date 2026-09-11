import json
from pathlib import Path
from tools.generate_gold import generate_gold


def test_stored_injection_corpus_consistency():
    corpus_dir = Path("corpus/stored-injection")
    assert corpus_dir.is_dir()

    res = generate_gold(str(corpus_dir))
    assert res["classes_found"] == 2
    assert res["findings_written"] == 6

    gold_path = corpus_dir / "gold.sarif.json"
    sarif_data = json.loads(gold_path.read_text(encoding="utf-8"))
    results = sarif_data["runs"][0]["results"]
    assert len(results) == 6

    rules = {r["ruleId"] for r in results}
    assert rules == {"CWE-079", "CWE-089"}

    # Verify cross-file codeFlows presence
    depth_results = [r for r in results if "codeFlows" in r]
    assert len(depth_results) == 2
