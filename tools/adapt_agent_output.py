#!/usr/bin/env python3
"""Output Adapter for LLM and Autonomous Agent SAST Findings (Issue #15).

Converts diverse LLM output formats (Markdown tables, JSON finding arrays, bullet lists,
or structured text) into standards-compliant SARIF v2.1.0 documents.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

CWE_RE = re.compile(r"\b(CWE-\d{3,4})\b", re.IGNORECASE)
FILE_LINE_RE = re.compile(r"([a-zA-Z0-9_\-./\\]+\.[a-zA-Z0-9]+)[:#\s]+(?:line\s+)?(\d+)", re.IGNORECASE)


def parse_json_findings(text: str) -> Optional[List[Dict[str, Any]]]:
    """Attempts to parse raw JSON or JSON code-block containing finding dictionaries."""
    # Look for json fenced code block or raw json array/object
    json_str = text.strip()
    match = re.search(r"```(?:json)?\s*(\[.*?\]|\{.*?\})\s*```", text, re.DOTALL)
    if match:
        json_str = match.group(1).strip()

    try:
        data = json.loads(json_str)
        if isinstance(data, dict):
            # If wrapped in "findings" or "results" key
            for k in ("findings", "results", "vulnerabilities", "alerts"):
                if k in data and isinstance(data[k], list):
                    data = data[k]
                    break
            else:
                data = [data]
        if isinstance(data, list):
            findings = []
            for item in data:
                if not isinstance(item, dict):
                    continue
                # Extract file, line, rule
                uri = item.get("file") or item.get("filename") or item.get("path") or item.get("uri") or ""
                line = item.get("line") or item.get("start_line") or item.get("line_number") or item.get("startLine") or 0
                rule = item.get("cwe") or item.get("rule_id") or item.get("ruleId") or item.get("cwe_id") or item.get("type") or ""
                msg = item.get("message") or item.get("description") or item.get("title") or "LLM finding"
                
                # Check for CWE pattern in rule or message if not explicitly formatted
                cwe_match = CWE_RE.search(str(rule)) or CWE_RE.search(str(msg))
                rule_id = cwe_match.group(1).upper() if cwe_match else str(rule)

                try:
                    line_num = int(line)
                except (ValueError, TypeError):
                    line_num = 0

                if uri and rule_id:
                    findings.append({
                        "uri": str(uri).replace("\\", "/"),
                        "line": line_num,
                        "rule_id": rule_id,
                        "message": str(msg),
                    })
            if findings:
                return findings
    except (json.JSONDecodeError, ValueError):
        pass
    return None


def parse_markdown_table_findings(text: str) -> List[Dict[str, Any]]:
    """Parses markdown tables containing security alerts."""
    findings = []
    lines = text.splitlines()
    headers: List[str] = []

    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if not headers:
            headers = [c.lower() for c in cells]
            continue
        if all(set(c) <= {"-", " ", ":"} for c in cells):
            continue  # separator row

        row_dict = {headers[i]: cells[i] for i in range(min(len(headers), len(cells)))}
        
        uri = ""
        line_num = 0
        rule_id = ""
        msg = "LLM finding"

        for k, v in row_dict.items():
            if any(term in k for term in ("file", "path", "location", "uri")):
                # Might contain "sample.py:10"
                fl_match = FILE_LINE_RE.search(v)
                if fl_match:
                    uri = fl_match.group(1)
                    line_num = int(fl_match.group(2))
                else:
                    uri = v
            elif any(term in k for term in ("line", "start")):
                try:
                    line_num = int(re.sub(r"\D", "", v))
                except ValueError:
                    pass
            elif any(term in k for term in ("cwe", "rule", "vuln", "type", "weakness")):
                cwe_m = CWE_RE.search(v)
                if cwe_m:
                    rule_id = cwe_m.group(1).upper()
                else:
                    rule_id = v
            elif any(term in k for term in ("desc", "msg", "message", "detail", "title")):
                msg = v

        if uri:
            cwe_m = CWE_RE.search(stripped)
            if not rule_id and cwe_m:
                rule_id = cwe_m.group(1).upper()
            if rule_id:
                findings.append({
                    "uri": uri.replace("\\", "/"),
                    "line": line_num,
                    "rule_id": rule_id,
                    "message": msg,
                })
    return findings


def parse_text_findings(text: str) -> List[Dict[str, Any]]:
    """Parses free-form text or bulleted lists for findings like `path/file.py:12 - CWE-089`."""
    findings = []
    for line in text.splitlines():
        cwe_match = CWE_RE.search(line)
        fl_match = FILE_LINE_RE.search(line)
        if cwe_match and fl_match:
            findings.append({
                "uri": fl_match.group(1).replace("\\", "/"),
                "line": int(fl_match.group(2)),
                "rule_id": cwe_match.group(1).upper(),
                "message": line.strip("-*# \t"),
            })
    return findings


def convert_to_sarif(findings: List[Dict[str, Any]], tool_name: str = "llm-security-agent") -> Dict[str, Any]:
    """Wraps parsed findings into standard SARIF v2.1.0 document."""
    results = []
    for f in findings:
        results.append({
            "ruleId": f["rule_id"],
            "message": {"text": f.get("message", "Security alert")},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": f["uri"]},
                        "region": {"startLine": f["line"]},
                    }
                }
            ],
        })

    return {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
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


def parse_telemetry(text: str) -> Dict[str, Any]:
    """Extracts telemetry (token usage, latency, economic cost) from raw agent outputs/logs."""
    result: Dict[str, Any] = {
        "prompt_tokens": None,
        "completion_tokens": None,
        "total_tokens": None,
        "duration_seconds": None,
        "cost_usd": None,
    }

    # 1. Attempt JSON extraction
    json_str = text.strip()
    match = re.search(r"```(?:json)?\s*(\[.*?\]|\{.*?\})\s*```", text, re.DOTALL)
    if match:
        json_str = match.group(1).strip()

    try:
        data = json.loads(json_str)
        if isinstance(data, dict):
            containers = [data]
            for k in ("usage", "telemetry", "stats", "metadata", "metrics", "tokens", "token_usage", "cost"):
                if isinstance(data.get(k), dict):
                    containers.append(data[k])

            for d in containers:
                for pk in ("prompt_tokens", "input_tokens", "prompt_eval_count", "promptTokens", "inputTokens", "input"):
                    if pk in d and isinstance(d[pk], (int, float)):
                        result["prompt_tokens"] = int(d[pk])
                        break
                for ck in ("completion_tokens", "output_tokens", "eval_count", "completionTokens", "outputTokens", "output"):
                    if ck in d and isinstance(d[ck], (int, float)):
                        result["completion_tokens"] = int(d[ck])
                        break
                for tk in ("total_tokens", "totalTokens", "tokens", "total"):
                    if tk in d and isinstance(d[tk], (int, float)):
                        result["total_tokens"] = int(d[tk])
                        break
                for dk in ("duration_seconds", "duration", "latency_seconds", "latency", "elapsed_seconds", "elapsed", "time_seconds", "time_taken", "time"):
                    if dk in d and isinstance(d[dk], (int, float)):
                        result["duration_seconds"] = float(d[dk])
                        break
                for cost_k in ("cost_usd", "cost", "total_cost", "estimated_cost_usd", "estimated_cost", "totalCost"):
                    if cost_k in d and isinstance(d[cost_k], (int, float)):
                        result["cost_usd"] = float(d[cost_k])
                        break
    except (json.JSONDecodeError, ValueError):
        pass

    # 2. Free-form text / log regex extraction (if fields missing)
    if result["prompt_tokens"] is None:
        m = re.search(r"(?:prompt|input)\s+tokens?[:=\s]+([0-9,]+)", text, re.IGNORECASE)
        if m:
            result["prompt_tokens"] = int(m.group(1).replace(",", ""))

    if result["completion_tokens"] is None:
        m = re.search(r"(?:completion|output)\s+tokens?[:=\s]+([0-9,]+)", text, re.IGNORECASE)
        if m:
            result["completion_tokens"] = int(m.group(1).replace(",", ""))

    if result["total_tokens"] is None:
        m = re.search(r"(?:total\s+tokens?|tokens?\s+used)[:=\s]+([0-9,]+)", text, re.IGNORECASE)
        if m:
            result["total_tokens"] = int(m.group(1).replace(",", ""))

    if result["duration_seconds"] is None:
        m = re.search(r"(?:duration|latency|elapsed|time(?:\s+taken)?|took)[:=\s]+([0-9.]+)\s*s(?:ec(?:onds)?)?", text, re.IGNORECASE)
        if m:
            try:
                result["duration_seconds"] = float(m.group(1))
            except ValueError:
                pass

    if result["cost_usd"] is None:
        m = re.search(r"(?:total\s+cost|cost(?:_usd)?|estimated\s+cost)[:=\s]+\$?([0-9.]+)(?:\s*usd)?", text, re.IGNORECASE)
        if m:
            try:
                result["cost_usd"] = float(m.group(1))
            except ValueError:
                pass

    # Reconcile total tokens if not directly parsed
    if result["total_tokens"] is None and result["prompt_tokens"] is not None and result["completion_tokens"] is not None:
        result["total_tokens"] = result["prompt_tokens"] + result["completion_tokens"]

    return result


def adapt_agent_output(input_text: str, tool_name: str = "llm-security-agent") -> Dict[str, Any]:
    """Extracts findings and telemetry from agent text/markdown/json and returns SARIF v2.1.0 dict."""
    telemetry = parse_telemetry(input_text)
    # 1. Try JSON
    findings = parse_json_findings(input_text)
    if not findings:
        # 2. Try Markdown table
        findings = parse_markdown_table_findings(input_text)
    if not findings:
        # 3. Try free-form text / line-by-line regex
        findings = parse_text_findings(input_text)
    if not findings:
        findings = []

    sarif = convert_to_sarif(findings, tool_name=tool_name)
    if any(v is not None for v in telemetry.values()):
        sarif["runs"][0]["properties"] = {"telemetry": telemetry}
    return sarif


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert LLM / Agent security output into SARIF v2.1.0")
    parser.add_argument("--input", "-i", required=True, help="Path to raw LLM output file or '-' for stdin")
    parser.add_argument("--output", "-o", default=None, help="Destination SARIF file path (default: stdout)")
    parser.add_argument("--tool-name", default="llm-security-agent", help="Tool driver name in SARIF (default: llm-security-agent)")
    args = parser.parse_args()

    if args.input == "-":
        content = sys.stdin.read()
    else:
        in_path = Path(args.input)
        if not in_path.is_file():
            print(f"Error: Input file does not exist: {args.input}", file=sys.stderr)
            return 1
        content = in_path.read_text(encoding="utf-8")

    sarif = adapt_agent_output(content, tool_name=args.tool_name)
    sarif_json = json.dumps(sarif, indent=2)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(sarif_json, encoding="utf-8")
    else:
        print(sarif_json)

    return 0


if __name__ == "__main__":
    sys.exit(main())
