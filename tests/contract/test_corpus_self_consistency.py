"""Contract test: for each language, the corpus's own gold.sarif.json must be internally
self-consistent (FR-006, SC-001) and structurally valid SARIF v2.1.0 (research.md #7, closing
/speckit-analyze finding D1). Parametrized per corpus/TAXONOMY.md's per-language class counts.

Expected to fail for a language until that language's rollout phase completes — that is the
correct pre-corpus state. For java/go/python that phase was specs/001-java-go-python-corpus's
T010-T032/T033-T055/T056-T075; for rust it is specs/002-rust-corpus's Phase 3-5 (T006-T038)."""
import json
from pathlib import Path

import pytest

from tools.evaluate_scanner import evaluate_scanner
from tools.generate_gold import _load_needs_3rd_variant, generate_gold, validate_sarif_structure

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
TAXONOMY_PATH = REPO_ROOT / "corpus" / "TAXONOMY.md"

# Per corpus/TAXONOMY.md "Totals" line.
EXPECTED_CLASS_COUNTS = {
    "java": 20,
    "go": 20,
    "python": 17,
    "rust": 23,
    "zig": 23,
    "c": 23,
    "cpp": 23,
    "javascript": 17,
    "csharp": 20,
    "typescript": 17,
    "php": 17,
    "solidity": 10,
}


@pytest.mark.parametrize("language", ["java", "go", "python", "rust", "zig", "c", "cpp", "javascript", "csharp", "typescript", "php", "solidity"])
def test_corpus_self_consistency(language):
    root_dir = REPO_ROOT / "corpus" / language
    needs_3rd_variant = _load_needs_3rd_variant(TAXONOMY_PATH, language=language)

    result = generate_gold(str(root_dir), needs_3rd_variant=needs_3rd_variant)

    assert result["classes_found"] == EXPECTED_CLASS_COUNTS[language], (
        f"{language} corpus incomplete: found {result['classes_found']} classes, "
        f"expected {EXPECTED_CLASS_COUNTS[language]} per corpus/TAXONOMY.md"
    )

    gold_path = root_dir / "gold.sarif.json"
    before = gold_path.read_bytes()
    generate_gold(str(root_dir), needs_3rd_variant=needs_3rd_variant)
    after = gold_path.read_bytes()
    assert before == after, "generate_gold.py must be deterministic (constitution Principle II)"

    doc = json.loads(gold_path.read_text())
    validate_sarif_structure(doc)  # raises if not structurally valid SARIF v2.1.0

    eval_result = evaluate_scanner(str(gold_path), str(gold_path))
    assert eval_result["metrics"]["Precision"] == 1.0
    assert eval_result["metrics"]["Recall"] == 1.0
    assert eval_result["metrics"]["False_Positives"] == 0
    assert eval_result["metrics"]["False_Negatives"] == 0
    assert eval_result["metrics"]["True_Positives"] == result["findings_written"]
