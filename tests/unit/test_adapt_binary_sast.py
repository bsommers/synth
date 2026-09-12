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


def test_adapt_binja_json():
    binja_input = json.dumps({
        "tags": [
            {
                "file_path": "lib.s",
                "hlil_line": 25,
                "name": "CWE-787",
                "comment": "Out of bounds write",
            }
        ]
    })
    sarif = convert_binary_output_to_sarif(binja_input, tool_type="binja")
    results = sarif["runs"][0]["results"]
    assert len(results) == 1
    assert results[0]["ruleId"] == "CWE-787"
    assert results[0]["locations"][0]["physicalLocation"]["artifactLocation"]["uri"] == "lib.s"
    assert results[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == 25


@pytest.mark.parametrize("tool_type", ["ghidra", "angr", "binja"])
def test_adapt_hex_address_offsets(tool_type):
    cases = [
        ("0x4010a0", 0x4010A0),
        ("0X00401122", 0x401122),
        ("0x0", 1),
    ]
    for hex_val, expected_line in cases:
        payload = json.dumps([{
            "file": "target.s",
            "source": "target.s",
            "file_path": "target.s",
            "address_offset": hex_val,
            "line": hex_val,
            "source_line": hex_val,
            "hlil_line": hex_val,
            "cwe": "CWE-121",
        }])
        sarif = convert_binary_output_to_sarif(payload, tool_type=tool_type)
        results = sarif["runs"][0]["results"]
        assert len(results) == 1
        assert results[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == expected_line


@pytest.mark.parametrize("tool_type", ["ghidra", "angr", "binja"])
def test_adapt_invalid_line_offsets(tool_type):
    invalid_cases = ["invalid", "", "0xZZZ", None, "not_a_hex"]
    for inv in invalid_cases:
        payload = json.dumps([{
            "file": "target.s",
            "source": "target.s",
            "file_path": "target.s",
            "address_offset": inv,
            "line": inv,
            "source_line": inv,
            "hlil_line": inv,
            "cwe": "CWE-121",
        }])
        sarif = convert_binary_output_to_sarif(payload, tool_type=tool_type)
        results = sarif["runs"][0]["results"]
        assert len(results) == 1
        assert results[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == 1

