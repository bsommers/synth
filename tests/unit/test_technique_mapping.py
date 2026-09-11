"""Unit tests for tools.technique_mapping (specs/007-codeflows-partial-credit).

Constitution Principle IV: Test-first for mapping parsing and validation.
Tests for User Story 2 (task T021).
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

try:
    from tools.technique_mapping import load_technique_mapping, validate_technique_mapping
except ImportError:
    load_technique_mapping = None
    validate_technique_mapping = None


SAMPLE_TAXONOMY = """| CWE | Description | needs_3rd_variant |
|---|---|---|
| CWE-089 | SQL Injection | no |
| CWE-078 | Command Injection | no |
| CWE-502 | Deserialization | no |
| CWE-276 | Incorrect Permissions | no |
"""

SAMPLE_MAPPING_VALID = """| CWE | ATT&CK Technique(s) | ATLAS Technique(s) | Notes |
|---|---|---|---|
| CWE-089 | T1190 | | SQL injection via web app |
| CWE-078 | T1059.001 | | Command injection |
| CWE-502 | T1055 | AML.T0010 | Deserialization & ML model poisoning |
| CWE-276 | | | none — default permissions have no direct MITRE technique |
"""

SAMPLE_MAPPING_INVALID = """| CWE | ATT&CK Technique(s) | ATLAS Technique(s) | Notes |
|---|---|---|---|
| CWE-089 | INVALID_ID | | Bad ATT&CK ID |
| CWE-078 | T1059 | BAD_ATLAS | Bad ATLAS ID |
| CWE-502 | | | Missing mapping with no fallback |
"""


def _write_file(tmp_path, name, content):
    p = tmp_path / name
    p.write_text(content)
    return str(p)


def test_load_technique_mapping_parses_rows(tmp_path):
    """Test that load_technique_mapping parses markdown table into structured dict."""
    assert load_technique_mapping is not None, "load_technique_mapping must be implemented"
    map_path = _write_file(tmp_path, "mapping.md", SAMPLE_MAPPING_VALID)
    res = load_technique_mapping(map_path)

    assert "CWE-089" in res
    assert res["CWE-089"]["attck"] == ["T1190"]
    assert res["CWE-089"]["atlas"] == []
    assert "SQL injection" in res["CWE-089"]["note"]

    assert "CWE-502" in res
    assert res["CWE-502"]["attck"] == ["T1055"]
    assert res["CWE-502"]["atlas"] == ["AML.T0010"]

    assert "CWE-276" in res
    assert res["CWE-276"]["attck"] == []
    assert res["CWE-276"]["atlas"] == []
    assert "none" in res["CWE-276"]["note"].lower()


def test_validate_technique_mapping_success(tmp_path):
    """Test validation succeeds when all taxonomy classes are properly mapped."""
    assert validate_technique_mapping is not None, "validate_technique_mapping must be implemented"
    tax_path = _write_file(tmp_path, "taxonomy.md", SAMPLE_TAXONOMY)
    map_path = _write_file(tmp_path, "mapping.md", SAMPLE_MAPPING_VALID)

    result = validate_technique_mapping(tax_path, map_path)
    assert result["classes_checked"] == 4
    assert result["unmapped"] == []
    assert result["malformed_ids"] == []


def test_validate_technique_mapping_detects_errors(tmp_path):
    """Test validation catches missing classes, empty rows without none, and malformed IDs."""
    assert validate_technique_mapping is not None, "validate_technique_mapping must be implemented"
    tax_path = _write_file(tmp_path, "taxonomy.md", SAMPLE_TAXONOMY)
    map_path = _write_file(tmp_path, "mapping.md", SAMPLE_MAPPING_INVALID)

    result = validate_technique_mapping(tax_path, map_path)
    # CWE-276 is missing completely from SAMPLE_MAPPING_INVALID
    # CWE-502 has both empty and no none marker
    assert "CWE-276" in result["unmapped"]
    assert "CWE-502" in result["unmapped"]

    malformed = result["malformed_ids"]
    assert any(m["cwe_id"] == "CWE-089" and m["value"] == "INVALID_ID" for m in malformed)
    assert any(m["cwe_id"] == "CWE-078" and m["value"] == "BAD_ATLAS" for m in malformed)


def test_cli_validate_technique_mapping(tmp_path):
    """Test CLI execution and exit codes for tools/technique_mapping.py."""
    tax_path = _write_file(tmp_path, "taxonomy.md", SAMPLE_TAXONOMY)
    map_path = _write_file(tmp_path, "mapping.md", SAMPLE_MAPPING_VALID)

    cmd = [
        sys.executable,
        "tools/technique_mapping.py",
        "--validate",
        "--taxonomy",
        tax_path,
        "--mapping",
        map_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    assert proc.returncode == 0, f"Expected 0, got {proc.returncode}, stderr: {proc.stderr}"
    data = json.loads(proc.stdout)
    assert data["classes_checked"] == 4
    assert data["unmapped"] == []

    # Invalid mapping -> exit 1
    bad_map_path = _write_file(tmp_path, "bad_mapping.md", SAMPLE_MAPPING_INVALID)
    cmd_bad = [
        sys.executable,
        "tools/technique_mapping.py",
        "--validate",
        "--taxonomy",
        tax_path,
        "--mapping",
        bad_map_path,
    ]
    proc_bad = subprocess.run(cmd_bad, capture_output=True, text=True)
    assert proc_bad.returncode == 1


def test_cli_standalone_validate_technique_mapping(tmp_path):
    """Test CLI execution for tools/validate_technique_mapping.py wrapper."""
    tax_path = _write_file(tmp_path, "taxonomy.md", SAMPLE_TAXONOMY)
    map_path = _write_file(tmp_path, "mapping.md", SAMPLE_MAPPING_VALID)

    cmd = [
        sys.executable,
        "tools/validate_technique_mapping.py",
        "--taxonomy",
        tax_path,
        "--mapping",
        map_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    assert proc.returncode == 0, f"Expected 0, got {proc.returncode}, stderr: {proc.stderr}"
    data = json.loads(proc.stdout)
    assert data["classes_checked"] == 4
    assert data["unmapped"] == []

    # Default invocation runs on actual repo corpus files
    cmd_default = [sys.executable, "tools/validate_technique_mapping.py"]
    proc_default = subprocess.run(cmd_default, capture_output=True, text=True)
    assert proc_default.returncode == 0, f"Expected 0, got {proc_default.returncode}, stderr: {proc_default.stderr}"


def test_rule_aliases_lookup_and_matching():
    from tools.technique_mapping import get_rule_aliases, rules_match

    assert "CWE-077" in get_rule_aliases("CWE-078")
    assert "CWE-078" in get_rule_aliases("CWE-077")
    assert "CWE-022" in get_rule_aliases("CWE-434")

    assert rules_match("CWE-078", "CWE-078", allow_aliases=False)
    assert not rules_match("CWE-078", "CWE-077", allow_aliases=False)
    assert rules_match("CWE-078", "CWE-077", allow_aliases=True)
    assert rules_match("CWE-434", "CWE-022", allow_aliases=True)


