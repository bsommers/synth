"""Unit tests for tools.adapt_agent_output (Issue #15)."""
import json

from tools.adapt_agent_output import adapt_agent_output, parse_json_findings, parse_markdown_table_findings, parse_text_findings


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
