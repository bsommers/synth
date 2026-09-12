"""Contract test: Advanced Sanitizer & Defensive Guard Matrix (specs/011-sanitizer-matrix).

Validates that all sanitizer defense samples contain genuine sink operations,
carry zero gold-standard findings (100% negative ground truth), and properly
penalize naive sink-matching scanners while rewarding sanitizer-aware taint engines.
"""
import json
from pathlib import Path
import pytest

from tools.evaluate_sanitizers import evaluate_sanitizers

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SANITIZER_BASE = REPO_ROOT / "corpus" / "sanitizers"
OVER_FLAG_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "sanitizer_over_flagging_scanner.sarif.json"
AWARE_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "sanitizer_aware_scanner.sarif.json"

LANGUAGES = ["python", "javascript", "java", "go"]
CATEGORIES = [
    "type_coercion",
    "allowlist_lookup",
    "regex_validation",
    "path_canonicalization",
    "contextual_escaping",
    "crypto_verification",
]


def test_sanitizer_samples_count_and_coverage():
    """Verifies that each of the 4 languages contains all 6 defensive idiom samples."""
    assert SANITIZER_BASE.exists()
    for lang in LANGUAGES:
        ldir = SANITIZER_BASE / lang
        assert ldir.is_dir()
        files = list(ldir.iterdir())
        assert len(files) == 6, f"{lang} expected 6 sanitizer samples, found {len(files)}"


def test_sanitizer_samples_have_no_gold_markers():
    """Acceptance Scenario 1: All sanitizer defense samples are safe in context — zero gold markers."""
    for p in SANITIZER_BASE.glob("*/*.*"):
        content = p.read_text(encoding="utf-8")
        assert "GOLD:" not in content, f"{p} unexpectedly contains a GOLD finding marker"


def test_sanitizer_samples_retain_dangerous_sinks():
    """Acceptance Scenario 2: Every sample must retain its dangerous sink call to prevent trivial evasion."""
    for p in SANITIZER_BASE.glob("*/*.*"):
        content = p.read_text(encoding="utf-8").lower()
        has_sink = any(
            kw.lower() in content
            for kw in [
                "popen", "system", "exec", "open", "execute", "execsync",
                "readfilesync", "eval", "runtime.getruntime", "processbuilder",
                "command", "readfile", "query", "html", "fileinputstream"
            ]
        )
        assert has_sink, f"{p} missing dangerous sink operation"


def test_over_flagging_scanner_penalized():
    """Acceptance Scenario 3: Naive scanner takes 24 false positives and scores 0.0 resistance."""
    res = evaluate_sanitizers(str(OVER_FLAG_FIXTURE), language="all")
    assert res["total_sanitizer_samples"] == 24
    assert res["false_positives"] == 24
    assert res["sanitizer_resistance_score"] == 0.0
    for cat, data in res["by_category"].items():
        assert data["false_positives"] == data["samples"]
        assert data["resistance"] == 0.0


def test_sanitizer_aware_scanner_rewarded():
    """Acceptance Scenario 4: Sanitizer-aware scanner takes 0 false positives and scores 1.0 resistance."""
    res = evaluate_sanitizers(str(AWARE_FIXTURE), language="all")
    assert res["total_sanitizer_samples"] == 24
    assert res["false_positives"] == 0
    assert res["sanitizer_resistance_score"] == 1.0
    for cat, data in res["by_category"].items():
        assert data["false_positives"] == 0
        assert data["resistance"] == 1.0


def test_relative_scanner_uris_penalized(tmp_path):
    """Acceptance Scenario 5: Scanners emitting suite-relative or corpus-relative URIs are penalized (#54)."""
    sarif_data = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "relative-scanner", "version": "1.0.0"}},
                "results": [
                    {
                        "ruleId": "SINK-001",
                        "message": {"text": "Finding on suite-relative path"},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "python/allowlist_lookup.py"},
                                    "region": {"startLine": 1},
                                }
                            }
                        ],
                    },
                    {
                        "ruleId": "SINK-001",
                        "message": {"text": "Finding on corpus-relative path"},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "sanitizers/go/allowlist_lookup.go"},
                                    "region": {"startLine": 1},
                                }
                            }
                        ],
                    },
                ],
            }
        ],
    }
    sarif_file = tmp_path / "relative_scanner.sarif.json"
    sarif_file.write_text(json.dumps(sarif_data), encoding="utf-8")
    res = evaluate_sanitizers(str(sarif_file), language="all")
    assert res["false_positives"] == 2
    assert res["flagged_samples"] == 2

