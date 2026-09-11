"""Unit tests for declared capabilities matrix (Issue #35).

Per constitution & contracts: verifies pre-registered scanner rules matrix.
"""
import json
from pathlib import Path
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
MAPPING_FILE = REPO_ROOT / "mappings" / "declared_capabilities.json"


def test_declared_capabilities_exists_and_valid():
    assert MAPPING_FILE.exists(), f"{MAPPING_FILE} must exist"
    data = json.loads(MAPPING_FILE.read_text(encoding="utf-8"))
    assert "scanners" in data
    scanners = data["scanners"]
    expected_scanners = ["flowscope", "bandit", "semgrep", "codeql", "gosec", "flawfinder"]
    for s in expected_scanners:
        assert s in scanners, f"Missing scanner {s} in capabilities"
        for lang, cwes in scanners[s].items():
            assert isinstance(cwes, list)
            assert len(cwes) > 0
            for cwe in cwes:
                assert cwe.startswith("CWE-"), f"Malformed CWE ID: {cwe}"
