"""Contract test: Python Async Suite (specs/019-async-event-loop-depth).

Validates that corpus/async-python/ meets synthetic corpus standards, uses asyncio
constructs across 8 flow-bearing classes, produces valid SARIF v2.1.0 ground truth,
and achieves 100% codeFlows flow fidelity.
"""
import json
from pathlib import Path
import pytest

from tools.evaluate_scanner import evaluate_scanner
from tools.generate_gold import _load_needs_3rd_variant, generate_gold, validate_sarif_structure
from tools.score_codeflows import score_codeflows

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
ASYNC_PYTHON_DIR = REPO_ROOT / "corpus" / "async-python"
TAXONOMY_PATH = REPO_ROOT / "corpus" / "TAXONOMY.md"

EXPECTED_CLASSES = 8
EXPECTED_FINDINGS = 35  # 19 single-function (3x3 for CWE-078/079/089, 2x5 for others) + 8 interproc + 8 crossfile


def test_async_python_gold_generation_and_self_consistency():
    """Verifies that generate_gold generates a valid SARIF v2.1.0 file with 100% precision and recall."""
    assert ASYNC_PYTHON_DIR.exists(), f"Directory missing: {ASYNC_PYTHON_DIR}"

    needs_3rd_variant = _load_needs_3rd_variant(TAXONOMY_PATH, language="async-python")
    result = generate_gold(str(ASYNC_PYTHON_DIR), needs_3rd_variant=needs_3rd_variant)

    assert result["classes_found"] == EXPECTED_CLASSES
    assert result["findings_written"] == EXPECTED_FINDINGS

    gold_path = ASYNC_PYTHON_DIR / "gold.sarif.json"
    assert gold_path.exists()

    before = gold_path.read_bytes()
    generate_gold(str(ASYNC_PYTHON_DIR), needs_3rd_variant=needs_3rd_variant)
    after = gold_path.read_bytes()
    assert before == after, "generate_gold must be deterministic"

    doc = json.loads(gold_path.read_text(encoding="utf-8"))
    validate_sarif_structure(doc)

    eval_result = evaluate_scanner(str(gold_path), str(gold_path))
    metrics = eval_result["metrics"]
    assert metrics["Precision"] == 1.0
    assert metrics["Recall"] == 1.0
    assert metrics["False_Positives"] == 0
    assert metrics["False_Negatives"] == 0
    assert metrics["True_Positives"] == EXPECTED_FINDINGS


def test_async_python_codeflows_fidelity():
    """Verifies that SARIF codeFlows achieve 100% flow fidelity for all depth samples."""
    gold_path = ASYNC_PYTHON_DIR / "gold.sarif.json"
    assert gold_path.exists(), "gold.sarif.json must exist before scoring codeFlows"

    score_result = score_codeflows(str(gold_path), str(gold_path), tolerance=3)
    fidelity = score_result["flow_fidelity"]

    # 8 interprocedural + 8 cross_file = 16 flow-bearing depth samples
    assert fidelity["overall"]["eligible"] == 16
    assert fidelity["overall"]["flow_matched"] == 16
    assert fidelity["overall"]["flow_wrong_source"] == 0
    assert fidelity["overall"]["no_flow_reported"] == 0

    assert fidelity["by_shape"]["interprocedural"]["eligible"] == 8
    assert fidelity["by_shape"]["interprocedural"]["flow_matched"] == 8

    assert fidelity["by_shape"]["cross_file"]["eligible"] == 8
    assert fidelity["by_shape"]["cross_file"]["flow_matched"] == 8


def test_async_python_uses_asyncio_constructs():
    """Verifies that asyncio constructs are present across the corpus/async-python suite."""
    all_code = ""
    for path in ASYNC_PYTHON_DIR.rglob("*.py"):
        all_code += path.read_text(encoding="utf-8") + "\n"

    assert "async def " in all_code
    assert "await " in all_code
    assert "asyncio.create_task" in all_code
    assert "asyncio.gather" in all_code
    assert "asyncio.Queue" in all_code
    assert "async for " in all_code
