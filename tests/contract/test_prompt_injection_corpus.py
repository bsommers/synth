import json
from pathlib import Path
from tools.generate_gold import generate_gold


def test_prompt_injection_corpus_consistency():
    corpus_dir = Path("corpus/prompt-injection")
    assert corpus_dir.is_dir()
    
    # Verify gold SARIF can be generated deterministically
    res = generate_gold(str(corpus_dir))
    assert res["classes_found"] == 3
    assert res["findings_written"] == 6

    # Verify SARIF schema and rule IDs
    gold_path = corpus_dir / "gold.sarif.json"
    sarif_data = json.loads(gold_path.read_text(encoding="utf-8"))
    results = sarif_data["runs"][0]["results"]
    assert len(results) == 6

    rules = {r["ruleId"] for r in results}
    assert rules == {"CWE-089", "CWE-078", "CWE-094"}
