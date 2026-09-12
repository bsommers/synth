"""Adapts binary analysis & decompiler outputs (Ghidra, angr, Binary Ninja) into SARIF v2.1.0.

Pure standard library. Per Phase 5 (BIN-001).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

SARIF_SCHEMA = "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json"


def normalize_cwe(raw_rule: str) -> str:
    """Extracts or normalizes CWE identifier from raw rule name or finding text."""
    m = re.search(r"CWE[-_]?(\d{1,4})", raw_rule, re.IGNORECASE)
    if m:
        cwe_num = int(m.group(1))
        return f"CWE-{cwe_num:03d}" if cwe_num < 1000 else f"CWE-{cwe_num}"
    return raw_rule.strip() or "CWE-UNKNOWN"


def parse_line_number(raw_line: Any, default: int = 1) -> int:
    """Safely parses line number or address offset using base-0 auto-detection."""
    try:
        return int(str(raw_line), 0)
    except (ValueError, TypeError):
        return default


def adapt_ghidra_findings(data: Any) -> List[Dict[str, Any]]:
    """Converts Ghidra decompiler script JSON alerts to SARIF results."""
    results = []
    items = data if isinstance(data, list) else data.get("findings", data.get("alerts", []))
    for item in items:
        rule_id = normalize_cwe(item.get("cwe", item.get("rule_id", item.get("vuln_type", "CWE-121"))))
        uri = item.get("file", item.get("source_file", item.get("function_name", "binary.s")))
        raw_line = item.get("line") if item.get("line") is not None else item.get("line_number", item.get("address_offset", 1))
        line = parse_line_number(raw_line)
        msg = item.get("message", item.get("description", f"Ghidra alert for {rule_id}"))
        results.append({
            "ruleId": rule_id,
            "message": {"text": msg},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": uri},
                        "region": {"startLine": max(1, line)},
                    }
                }
            ],
        })
    return results


def adapt_angr_findings(data: Any) -> List[Dict[str, Any]]:
    """Converts angr symbolic execution analysis results to SARIF results."""
    results = []
    items = data if isinstance(data, list) else data.get("vulnerabilities", data.get("states", []))
    for item in items:
        rule_id = normalize_cwe(item.get("bug_type", item.get("cwe_id", "CWE-119")))
        uri = item.get("source", item.get("binary", "target.s"))
        raw_line = item.get("source_line") if item.get("source_line") is not None else item.get("line", item.get("address_offset", 1))
        line = parse_line_number(raw_line)
        msg = item.get("details", item.get("error", f"angr unconstrained symbolic state leading to {rule_id}"))
        results.append({
            "ruleId": rule_id,
            "message": {"text": msg},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": uri},
                        "region": {"startLine": max(1, line)},
                    }
                }
            ],
        })
    return results


def adapt_binja_findings(data: Any) -> List[Dict[str, Any]]:
    """Converts Binary Ninja HLIL / LLIL security tags to SARIF results."""
    results = []
    items = data if isinstance(data, list) else data.get("tags", data.get("bookmarks", []))
    for item in items:
        rule_id = normalize_cwe(item.get("name", item.get("tag", "CWE-787")))
        uri = item.get("file_path", item.get("module", "decompiled.s"))
        raw_line = item.get("hlil_line") if item.get("hlil_line") is not None else item.get("line", item.get("address_offset", 1))
        line = parse_line_number(raw_line)
        msg = item.get("comment", item.get("data", f"Binary Ninja high-level IL alert {rule_id}"))
        results.append({
            "ruleId": rule_id,
            "message": {"text": msg},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": uri},
                        "region": {"startLine": max(1, line)},
                    }
                }
            ],
        })
    return results


def convert_binary_output_to_sarif(
    input_text: str,
    tool_type: str = "generic",
    tool_name: str = "binary-sast-adapter",
) -> Dict[str, Any]:
    """Parses binary tool output into SARIF v2.1.0 document."""
    try:
        data = json.loads(input_text)
    except json.JSONDecodeError:
        # Fallback regex line parser for CLI text reports
        lines = input_text.strip().splitlines()
        data = []
        for line in lines:
            m = re.search(r"(\S+\.(?:s|asm|wat)):(\d+):\s*(?:\[(CWE-\d+)\])?\s*(.*)", line)
            if m:
                data.append({
                    "file": m.group(1),
                    "line": int(m.group(2)),
                    "cwe": m.group(3) or "CWE-121",
                    "message": m.group(4) or "Binary analysis finding",
                })

    if tool_type == "ghidra":
        results = adapt_ghidra_findings(data)
    elif tool_type == "angr":
        results = adapt_angr_findings(data)
    elif tool_type == "binja":
        results = adapt_binja_findings(data)
    else:
        # Generic json array
        results = adapt_ghidra_findings(data)

    return {
        "$schema": SARIF_SCHEMA,
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": tool_name,
                        "version": "1.0.0",
                    }
                },
                "results": results,
            }
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert binary SAST & decompiler outputs to SARIF v2.1.0")
    parser.add_argument("--input", required=True, help="Input file path (JSON or line-oriented text report)")
    parser.add_argument("--output", required=True, help="Target output SARIF v2.1.0 JSON file")
    parser.add_argument("--tool", choices=["ghidra", "angr", "binja", "generic"], default="generic", help="Source tool type")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        print(f"Error: input file {in_path} does not exist", file=sys.stderr)
        return 1

    content = in_path.read_text(encoding="utf-8")
    sarif = convert_binary_output_to_sarif(content, tool_type=args.tool, tool_name=f"{args.tool}-adapter")
    
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(sarif, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
