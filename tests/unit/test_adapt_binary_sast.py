"""Unit tests for tools.adapt_binary_sast (Phase 5)."""
import json
import subprocess
import sys
from pathlib import Path
import pytest

from tools.adapt_binary_sast import convert_binary_output_to_sarif, normalize_cwe

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


def test_normalize_cwe():
    assert normalize_cwe("CWE-121") == "CWE-121"
    assert normalize_cwe("cwe_78") == "CWE-078"
    assert normalize_cwe("stack_buffer_overflow_CWE-787") == "CWE-787"
    assert normalize_cwe("CWE-119_oob_read") == "CWE-119"


def test_adapt_ghidra_json():
    ghidra_input = json.dumps({
        "findings": [
            {
                "file": "target.s",
                "line": 15,
                "cwe": "CWE-121",
                "message": "Potential stack buffer overflow in function copy_user_input",
            }
        ]
    })
    sarif = convert_binary_output_to_sarif(ghidra_input, tool_type="ghidra")
    assert sarif["version"] == "2.1.0"
    results = sarif["runs"][0]["results"]
    assert len(results) == 1
    assert results[0]["ruleId"] == "CWE-121"
    assert results[0]["locations"][0]["physicalLocation"]["artifactLocation"]["uri"] == "target.s"
    assert results[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == 15


def test_adapt_angr_json():
    angr_input = json.dumps({
        "vulnerabilities": [
            {
                "binary": "firmware.s",
                "line": 42,
                "bug_type": "CWE-078",
                "details": "Controlled symbolic input flows to execve syscall",
            }
        ]
    })
    sarif = convert_binary_output_to_sarif(angr_input, tool_type="angr")
    results = sarif["runs"][0]["results"]
    assert len(results) == 1
    assert results[0]["ruleId"] == "CWE-078"
    assert results[0]["locations"][0]["physicalLocation"]["artifactLocation"]["uri"] == "firmware.s"
    assert results[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == 42


def test_adapt_cli_execution(tmp_path):
    in_file = tmp_path / "ghidra.json"
    out_file = tmp_path / "out.sarif.json"
    in_file.write_text(json.dumps([{"file": "app.s", "line": 10, "cwe": "CWE-190", "message": "int overflow"}]))

    cmd = [
        sys.executable,
        "tools/adapt_binary_sast.py",
        "--input",
        str(in_file),
        "--output",
        str(out_file),
        "--tool",
        "ghidra",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(REPO_ROOT))
    assert proc.returncode == 0
    assert out_file.exists()
    doc = json.loads(out_file.read_text())
    assert doc["runs"][0]["results"][0]["ruleId"] == "CWE-190"
