import json
from pathlib import Path
from tools.generate_gold import generate_gold


def test_crypto_jwt_ssrf_corpus_consistency():
    corpus_dir = Path("corpus/crypto-jwt-ssrf")
    assert corpus_dir.is_dir()

    res = generate_gold(str(corpus_dir))
    assert res["classes_found"] == 3
    assert res["findings_written"] == 6

    gold_path = corpus_dir / "gold.sarif.json"
    sarif_data = json.loads(gold_path.read_text(encoding="utf-8"))
    results = sarif_data["runs"][0]["results"]
    assert len(results) == 6

    rules = {r["ruleId"] for r in results}
    assert rules == {"CWE-327", "CWE-347", "CWE-918"}
