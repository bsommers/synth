"""Contract test: Go Async Suite (specs/019-async-event-loop-depth).

Validates that corpus/async-go/ meets synthetic corpus standards, uses Go concurrency,
goroutines, channels, and worker pools across 8 flow-bearing classes, produces valid
SARIF v2.1.0 ground truth, and achieves 100% codeFlows flow fidelity.
"""
import json
from pathlib import Path

import pytest

from tools.evaluate_scanner import evaluate_scanner
from tools.generate_gold import _load_needs_3rd_variant, generate_gold, validate_sarif_structure
from tools.score_codeflows import score_codeflows

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
ASYNC_GO_DIR = REPO_ROOT / "corpus" / "async-go"
TAXONOMY_PATH = REPO_ROOT / "corpus" / "TAXONOMY.md"

EXPECTED_CLASSES = 8
EXPECTED_FINDINGS = 35  # 19 single-function (3x3 for CWE-078/079/089, 2x5 for others) + 8 interproc + 8 crossfile


def test_async_go_gold_generation_and_self_consistency():
    """Verifies that generate_gold generates a valid SARIF v2.1.0 file with 100% precision and recall."""
    assert ASYNC_GO_DIR.exists(), f"Directory missing: {ASYNC_GO_DIR}"

    needs_3rd_variant = _load_needs_3rd_variant(TAXONOMY_PATH, language="async-go")
    result = generate_gold(str(ASYNC_GO_DIR), needs_3rd_variant=needs_3rd_variant)

    assert result["classes_found"] == EXPECTED_CLASSES
    assert result["findings_written"] == EXPECTED_FINDINGS

    gold_path = ASYNC_GO_DIR / "gold.sarif.json"
    assert gold_path.exists()

    before = gold_path.read_bytes()
    generate_gold(str(ASYNC_GO_DIR), needs_3rd_variant=needs_3rd_variant)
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


def test_async_go_codeflows_fidelity():
    """Verifies that SARIF codeFlows achieve 100% flow fidelity for all depth samples."""
    gold_path = ASYNC_GO_DIR / "gold.sarif.json"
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

    # Verify all 8 classes have 100% fidelity
    for cwe, shapes in fidelity["by_class"].items():
        for shape_name, bucket in shapes.items():
            assert bucket["eligible"] == 1, f"Class {cwe} {shape_name} should have 1 eligible flow"
            assert bucket["flow_matched"] == 1, f"Class {cwe} {shape_name} should have 1 flow-matched"


def test_async_go_uses_concurrency_constructs():
    """Verifies that Go concurrency and async channel constructs are present across the corpus/async-go suite."""
    all_code = ""
    for path in ASYNC_GO_DIR.rglob("*.go"):
        all_code += path.read_text(encoding="utf-8") + "\n"

    assert "go func(" in all_code
    assert "chan " in all_code
    assert "<-" in all_code
    assert "select {" in all_code


def test_async_go_cli_generation_and_scoring():
    """Validates python3 tools/generate_gold.py --language async-go and score_codeflows CLI."""
    import subprocess
    import sys

    gen_result = subprocess.run(
        [sys.executable, "tools/generate_gold.py", "--language", "async-go"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert gen_result.returncode == 0, f"generate_gold.py failed: {gen_result.stderr}"
    payload = json.loads(gen_result.stdout)
    assert payload["language"] == "async-go"
    assert payload["classes_found"] == 8
    assert payload["findings_written"] == 35

    score_result = subprocess.run(
        [
            sys.executable,
            "tools/score_codeflows.py",
            "--gold",
            "corpus/async-go/gold.sarif.json",
            "--scanner",
            "corpus/async-go/gold.sarif.json",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert score_result.returncode == 0, f"score_codeflows.py failed: {score_result.stderr}"
    score_data = json.loads(score_result.stdout)
    assert score_data["flow_fidelity"]["overall"]["eligible"] == 16
    assert score_data["flow_fidelity"]["overall"]["flow_matched"] == 16
    assert score_data["flow_fidelity"]["overall"]["flow_wrong_source"] == 0
    assert score_data["flow_fidelity"]["overall"]["no_flow_reported"] == 0

