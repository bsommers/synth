"""Unit tests for evaluate_sanitizers path matching across prefix variations (#54)."""
import json
from pathlib import Path
import tempfile
import pytest

from tools.evaluate_sanitizers import evaluate_sanitizers, matches_sanitizer_path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SAMPLE_PYTHON_ALLOWLIST = REPO_ROOT / "corpus" / "sanitizers" / "python" / "allowlist_lookup.py"
SAMPLE_JAVA_ALLOWLIST = REPO_ROOT / "corpus" / "sanitizers" / "java" / "AllowlistLookup.java"


def _make_sarif_file(uri: str, rule_id: str = "TEST-SINK") -> Path:
    sarif_data = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "test-scanner", "version": "1.0.0"}},
                "results": [
                    {
                        "ruleId": rule_id,
                        "message": {"text": "Sink detected"},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": uri},
                                    "region": {"startLine": 10},
                                }
                            }
                        ],
                    }
                ],
            }
        ],
    }
    tmp = tempfile.NamedTemporaryFile("w", suffix=".sarif.json", delete=False)
    json.dump(sarif_data, tmp)
    tmp.close()
    return Path(tmp.name)


@pytest.mark.parametrize(
    "uri",
    [
        "corpus/sanitizers/python/allowlist_lookup.py",
        "sanitizers/python/allowlist_lookup.py",
        "python/allowlist_lookup.py",
        "./python/allowlist_lookup.py",
        "allowlist_lookup.py",
        r"corpus\sanitizers\python\allowlist_lookup.py",
        r"python\allowlist_lookup.py",
        str(SAMPLE_PYTHON_ALLOWLIST.resolve()),
        f"file://{SAMPLE_PYTHON_ALLOWLIST.resolve()}",
        "/workspace/build/corpus/sanitizers/python/allowlist_lookup.py",
    ],
)
def test_matches_sanitizer_path_positive(uri: str):
    """Verifies that all valid candidate prefix variations match the target sanitizer sample."""
    assert matches_sanitizer_path(uri, SAMPLE_PYTHON_ALLOWLIST) is True


@pytest.mark.parametrize(
    "uri",
    [
        "corpus/vulnerabilities/python/allowlist_lookup.py",
        "other/python/allowlist_lookup.py",
        "python/unrelated_file.py",
        "corpus/sanitizers/python/other_file.py",
        "allowlist_lookup.py.bak",
        "prefix_allowlist_lookup.py",
    ],
)
def test_matches_sanitizer_path_negative(uri: str):
    """Verifies that paths outside the sanitizer sample do not match."""
    assert matches_sanitizer_path(uri, SAMPLE_PYTHON_ALLOWLIST) is False


def test_matches_sanitizer_path_case_insensitivity():
    """Verifies case insensitivity for languages like Java."""
    assert matches_sanitizer_path("java/allowlistlookup.java", SAMPLE_JAVA_ALLOWLIST) is True
    assert matches_sanitizer_path("AllowlistLookup.java", SAMPLE_JAVA_ALLOWLIST) is True
    assert matches_sanitizer_path("allowlistlookup.java", SAMPLE_JAVA_ALLOWLIST) is True


@pytest.mark.parametrize(
    "uri",
    [
        "corpus/sanitizers/python/allowlist_lookup.py",
        "sanitizers/python/allowlist_lookup.py",
        "python/allowlist_lookup.py",
        "allowlist_lookup.py",
    ],
)
def test_evaluate_sanitizers_detects_all_prefix_variations(uri: str):
    """Verifies evaluate_sanitizers catches false positives across prefix formats."""
    sarif_path = _make_sarif_file(uri)
    try:
        res = evaluate_sanitizers(str(sarif_path), language="python")
        assert res["false_positives"] == 1
        assert res["flagged_samples"] == 1
        assert res["by_category"]["allowlist_lookup"]["false_positives"] == 1
        assert res["by_category"]["allowlist_lookup"]["flagged_samples"] == 1
        assert res["findings"][0]["category"] == "allowlist_lookup"
    finally:
        sarif_path.unlink(missing_ok=True)
