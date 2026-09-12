"""Unit tests for tools.adapt_agent_output (Issue #15)."""
import json

from tools.adapt_agent_output import (
    adapt_agent_output,
    parse_json_findings,
    parse_markdown_table_findings,
    parse_telemetry,
    parse_text_findings,
)


def test_parse_json_array():
    raw_json = json.dumps([
        {"file": "sample_01.py", "line": 15, "cwe": "CWE-089", "message": "SQLi vulnerability"},
        {"file": "sample_02.py", "line": 20, "cwe": "CWE-078", "message": "Command injection"},
    ])
    findings = parse_json_findings(raw_json)
    assert findings is not None
    assert len(findings) == 2
    assert findings[0]["rule_id"] == "CWE-089"
    assert findings[0]["line"] == 15


def test_parse_markdown_table():
    md = (
        "# Security Report\n\n"
        "| File | Line | CWE | Description |\n"
        "|---|---|---|---|\n"
        "| sample_01.py | 12 | CWE-089 | SQL injection in db query |\n"
        "| sample_02.py | 45 | CWE-022 | Path traversal in file read |\n"
    )
    findings = parse_markdown_table_findings(md)
    assert len(findings) == 2
    assert findings[0]["uri"] == "sample_01.py"
    assert findings[0]["line"] == 12
    assert findings[0]["rule_id"] == "CWE-089"
    assert findings[1]["rule_id"] == "CWE-022"


def test_parse_text_findings():
    text = (
        "Here are the findings:\n"
        "- `app/main.py:30` - CWE-094 Code Injection via eval\n"
        "- `utils/helper.py:10` - CWE-502 Deserialization of untrusted data\n"
    )
    findings = parse_text_findings(text)
    assert len(findings) == 2
    assert findings[0]["uri"] == "app/main.py"
    assert findings[0]["line"] == 30
    assert findings[0]["rule_id"] == "CWE-094"


def test_adapt_agent_output_emits_valid_sarif():
    md = (
        "| File | Line | CWE | Message |\n"
        "|---|---|---|---|\n"
        "| src/db.py | 18 | CWE-089 | SQL Injection |\n"
    )
    sarif = adapt_agent_output(md, tool_name="claude-3.7-sonnet")
    assert sarif["version"] == "2.1.0"
    assert sarif["runs"][0]["tool"]["driver"]["name"] == "claude-3.7-sonnet"
    results = sarif["runs"][0]["results"]
    assert len(results) == 1
    assert results[0]["ruleId"] == "CWE-089"
    assert results[0]["locations"][0]["physicalLocation"]["region"]["startLine"] == 18


def test_parse_telemetry_json():
    raw = json.dumps({
        "findings": [{"file": "sample.py", "line": 10, "cwe": "CWE-089"}],
        "usage": {
            "prompt_tokens": 1500,
            "completion_tokens": 250,
            "total_tokens": 1750,
        },
        "duration_seconds": 3.42,
        "cost_usd": 0.00825,
    })
    telemetry = parse_telemetry(raw)
    assert telemetry["prompt_tokens"] == 1500
    assert telemetry["completion_tokens"] == 250
    assert telemetry["total_tokens"] == 1750
    assert telemetry["duration_seconds"] == 3.42
    assert telemetry["cost_usd"] == 0.00825


def test_parse_telemetry_text():
    text = (
        "Scan completed.\n"
        "Prompt Tokens: 2,000\n"
        "Completion Tokens: 500\n"
        "Duration: 12.5s\n"
        "Cost: $0.0135\n"
        "- sample.py:10 - CWE-089 SQL Injection\n"
    )
    telemetry = parse_telemetry(text)
    assert telemetry["prompt_tokens"] == 2000
    assert telemetry["completion_tokens"] == 500
    assert telemetry["total_tokens"] == 2500
    assert telemetry["duration_seconds"] == 12.5
    assert telemetry["cost_usd"] == 0.0135


def test_adapt_agent_output_attaches_telemetry():
    raw = json.dumps({
        "findings": [{"file": "sample.py", "line": 5, "cwe": "CWE-078"}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 50},
    })
    sarif = adapt_agent_output(raw)
    assert "properties" in sarif["runs"][0]
    assert "telemetry" in sarif["runs"][0]["properties"]
    t = sarif["runs"][0]["properties"]["telemetry"]
    assert t["prompt_tokens"] == 100
    assert t["completion_tokens"] == 50
    assert t["total_tokens"] == 150

