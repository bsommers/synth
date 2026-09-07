"""Unit tests for tools.score_codeflows (specs/007-codeflows-partial-credit).

Constitution Principle IV: Test-First for Scoring Logic.
Tests for User Story 1 (tasks T006-T011) are authored and verified to fail before
tools/score_codeflows.py is implemented.
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

# SUT import (will fail initially per test-first discipline)
try:
    from tools.score_codeflows import score_codeflows
except ImportError:
    score_codeflows = None


def _make_gold_sarif(findings):
    """Builds a minimal SARIF document for gold standard.

    findings is a list of dicts:
    {
        "rule_id": str,
        "uri": str,
        "sink_line": int,
        "source_uri": str (optional),
        "source_line": int (optional)
    }
    """
    results = []
    for f in findings:
        r = {
            "ruleId": f["rule_id"],
            "message": {"text": "gold"},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": f["uri"]},
                        "region": {"startLine": f["sink_line"]},
                    }
                }
            ],
        }
        if f.get("source_uri") and f.get("source_line"):
            r["codeFlows"] = [
                {
                    "threadFlows": [
                        {
                            "locations": [
                                {
                                    "location": {
                                        "physicalLocation": {
                                            "artifactLocation": {"uri": f["source_uri"]},
                                            "region": {"startLine": f["source_line"]},
                                        }
                                    }
                                },
                                {
                                    "location": {
                                        "physicalLocation": {
                                            "artifactLocation": {"uri": f["uri"]},
                                            "region": {"startLine": f["sink_line"]},
                                        }
                                    }
                                },
                            ]
                        }
                    ]
                }
            ]
        results.append(r)

    return {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{"tool": {"driver": {"name": "gold"}}, "results": results}],
    }


def _make_scanner_sarif(results_data):
    """Builds a minimal SARIF document for scanner output.

    results_data is a list of dicts:
    {
        "rule_id": str,
        "uri": str,
        "line": int,
        "code_flows": list of threadFlows, where each threadFlow is a list of (uri, line) tuples
                      or None if no codeFlows key should be emitted
    }
    """
    results = []
    for d in results_data:
        r = {
            "ruleId": d["rule_id"],
            "message": {"text": "scanner alert"},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": d["uri"]},
                        "region": {"startLine": d["line"]},
                    }
                }
            ],
        }
        if d.get("code_flows") is not None:
            # code_flows can be an empty list [] or a list of threadFlow lists
            thread_flows = []
            for tf_locs in d["code_flows"]:
                locs = []
                for u, l in tf_locs:
                    locs.append(
                        {
                            "location": {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": u},
                                    "region": {"startLine": l},
                                }
                            }
                        }
                    )
                thread_flows.append({"locations": locs})
            r["codeFlows"] = [{"threadFlows": thread_flows}]
        results.append(r)

    return {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{"tool": {"driver": {"name": "scanner"}}, "results": results}],
    }


def _write_sarif(tmp_path, name, data):
    p = tmp_path / name
    p.write_text(json.dumps(data, indent=2))
    return str(p)


def test_no_flow_reported_when_scanner_result_lacks_codeflows(tmp_path):
    """T006: Assert no_flow_reported outcome when scanner result lacks codeFlows."""
    assert score_codeflows is not None, "score_codeflows must be implemented"
    gold_data = _make_gold_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            }
        ]
    )
    scanner_data = _make_scanner_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 20,
                "code_flows": None,  # No codeFlows
            }
        ]
    )

    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    report = score_codeflows(gold_path, scanner_path)
    overall = report["flow_fidelity"]["overall"]
    assert overall["eligible"] == 1
    assert overall["flow_matched"] == 0
    assert overall["flow_wrong_source"] == 0
    assert overall["no_flow_reported"] == 1

    by_shape = report["flow_fidelity"]["by_shape"]["interprocedural"]
    assert by_shape["eligible"] == 1
    assert by_shape["no_flow_reported"] == 1

    by_class = report["flow_fidelity"]["by_class"]["CWE-089"]["interprocedural"]
    assert by_class["eligible"] == 1
    assert by_class["no_flow_reported"] == 1


def test_flow_matched_when_reported_endpoints_match_within_tolerance(tmp_path):
    """T007: Assert flow_matched outcome when reported threadFlow endpoints match gold source and sink within tolerance."""
    assert score_codeflows is not None, "score_codeflows must be implemented"
    gold_data = _make_gold_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            }
        ]
    )
    # Source is at line 6 (within tolerance 3 of gold 5), sink at 21 (within tolerance 3 of gold 20)
    scanner_data = _make_scanner_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 21,
                "code_flows": [
                    [
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 6),
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 21),
                    ]
                ],
            }
        ]
    )

    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    report = score_codeflows(gold_path, scanner_path, tolerance=3)
    overall = report["flow_fidelity"]["overall"]
    assert overall["eligible"] == 1
    assert overall["flow_matched"] == 1
    assert overall["flow_wrong_source"] == 0
    assert overall["no_flow_reported"] == 0


def test_flow_wrong_source_when_matches_sink_but_wrong_source(tmp_path):
    """T008: Assert flow_wrong_source outcome when reported threadFlow matches sink but not gold source (stays local)."""
    assert score_codeflows is not None, "score_codeflows must be implemented"
    gold_data = _make_gold_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            }
        ]
    )
    # Flow starts at line 18 (inside sink function, remote gold source is line 5)
    scanner_data = _make_scanner_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 20,
                "code_flows": [
                    [
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 18),
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 20),
                    ]
                ],
            }
        ]
    )

    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    report = score_codeflows(gold_path, scanner_path, tolerance=3)
    overall = report["flow_fidelity"]["overall"]
    assert overall["eligible"] == 1
    assert overall["flow_matched"] == 0
    assert overall["flow_wrong_source"] == 1
    assert overall["no_flow_reported"] == 0


def test_multiple_threadflows_match_if_any_candidate_starts_at_source(tmp_path):
    """T009: Assert multiple threadFlows match (flow_matched) if ANY candidate path starts at gold source."""
    assert score_codeflows is not None, "score_codeflows must be implemented"
    gold_data = _make_gold_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            }
        ]
    )
    # Multiple threadFlows: first one starts at wrong source (line 12), second one starts at gold source (line 5)
    scanner_data = _make_scanner_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 20,
                "code_flows": [
                    [
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 12),
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 20),
                    ],
                    [
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 5),
                        ("corpus/python/cwe-089-sql-injection/vuln_interproc_1.py", 20),
                    ],
                ],
            }
        ]
    )

    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    report = score_codeflows(gold_path, scanner_path, tolerance=3)
    overall = report["flow_fidelity"]["overall"]
    assert overall["eligible"] == 1
    assert overall["flow_matched"] == 1
    assert overall["flow_wrong_source"] == 0


def test_single_function_and_unmatched_and_source_only_excluded_from_flow_scoring(tmp_path):
    """T010: Assert single-function findings, unmatched findings (FPs), and source-only matches are excluded."""
    assert score_codeflows is not None, "score_codeflows must be implemented"
    gold_data = _make_gold_sarif(
        [
            # Single-function sample: no source_uri/source_line
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_variant_1.py",
                "sink_line": 10,
            },
            # Depth sample
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            },
        ]
    )
    scanner_data = _make_scanner_sarif(
        [
            # Match on single-function sample with a flow reported (must be ignored for flow fidelity)
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_variant_1.py",
                "line": 10,
                "code_flows": [
                    [
                        ("corpus/python/cwe-089-sql-injection/vuln_variant_1.py", 2),
                        ("corpus/python/cwe-089-sql-injection/vuln_variant_1.py", 10),
                    ]
                ],
            },
            # Unmatched finding (FP): completely unknown URI
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/unrelated.py",
                "line": 50,
                "code_flows": [
                    [
                        ("corpus/python/cwe-089-sql-injection/unrelated.py", 1),
                        ("corpus/python/cwe-089-sql-injection/unrelated.py", 50),
                    ]
                ],
            },
            # Finding that matches ONLY the gold source location (line 5), missing the sink (line 20)
            # This is an FP / non-TP on sink level, so it MUST NOT count as eligible for flow scoring
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 5,
                "code_flows": None,
            },
        ]
    )

    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    report = score_codeflows(gold_path, scanner_path)
    overall = report["flow_fidelity"]["overall"]
    # Neither single_function, FP, nor source-only match should contribute to eligible!
    assert overall["eligible"] == 0
    assert overall["flow_matched"] == 0
    assert overall["flow_wrong_source"] == 0
    assert overall["no_flow_reported"] == 0


def test_cli_options_and_exit_codes(tmp_path):
    """T011: Assert CLI options (--gold, --scanner, --tolerance) and exit codes per contract."""
    gold_data = _make_gold_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            }
        ]
    )
    scanner_data = _make_scanner_sarif(
        [
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 20,
                "code_flows": None,
            }
        ]
    )
    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    # 1. Success exit code 0 and valid JSON stdout
    cmd = [
        sys.executable,
        "tools/score_codeflows.py",
        "--gold",
        gold_path,
        "--scanner",
        scanner_path,
        "--tolerance",
        "2",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    assert proc.returncode == 0, f"Expected exit 0, got {proc.returncode}, stderr: {proc.stderr}"
    data = json.loads(proc.stdout)
    assert data["config"]["Line_Tolerance"] == 2
    assert "flow_fidelity" in data
    assert "by_shape" in data["flow_fidelity"]
    assert "by_class" in data["flow_fidelity"]
    assert "overall" in data["flow_fidelity"]

    # 2. Missing file exit code 1
    cmd_bad = [
        sys.executable,
        "tools/score_codeflows.py",
        "--gold",
        "nonexistent.sarif.json",
        "--scanner",
        scanner_path,
    ]
    proc_bad = subprocess.run(cmd_bad, capture_output=True, text=True)
    assert proc_bad.returncode == 1
    assert "Error" in proc_bad.stderr or "error" in proc_bad.stderr.lower()


def test_by_technique_aggregation(tmp_path, monkeypatch):
    """T022: Assert by_technique aggregates TP, FP, FN per technique ID."""
    gold_data = _make_gold_sarif(
        [
            # CWE-089 TP
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "sink_line": 20,
                "source_uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "source_line": 5,
            },
            # CWE-502 FN (not flagged by scanner)
            {
                "rule_id": "CWE-502",
                "uri": "corpus/python/cwe-502-deserialization-of-untrusted-data/vuln_variant_1.py",
                "sink_line": 30,
            },
        ]
    )
    scanner_data = _make_scanner_sarif(
        [
            # TP for CWE-089
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/vuln_interproc_1.py",
                "line": 20,
                "code_flows": None,
            },
            # FP for CWE-089 (unrelated file)
            {
                "rule_id": "CWE-089",
                "uri": "corpus/python/cwe-089-sql-injection/bogus.py",
                "line": 100,
                "code_flows": None,
            },
        ]
    )

    gold_path = _write_sarif(tmp_path, "gold.sarif.json", gold_data)
    scanner_path = _write_sarif(tmp_path, "scanner.sarif.json", scanner_data)

    mapping_content = """| CWE | ATT&CK Technique(s) | ATLAS Technique(s) | Notes |
|---|---|---|---|
| CWE-089 | T1190 | | SQL Injection |
| CWE-502 | T1055 | AML.T0010 | Deserialization |
"""
    map_file = tmp_path / "TECHNIQUE_MAPPING.md"
    map_file.write_text(mapping_content)

    # Monkeypatch load_technique_mapping and Path("corpus/TECHNIQUE_MAPPING.md")
    import tools.score_codeflows as sc_mod
    def mock_loader(p):
        return {
            "CWE-089": {"attck": ["T1190"], "atlas": [], "note": ""},
            "CWE-502": {"attck": ["T1055"], "atlas": ["AML.T0010"], "note": ""},
        }

    monkeypatch.setattr(sc_mod, "load_technique_mapping", mock_loader)
    monkeypatch.setattr(sc_mod, "Path", lambda p: map_file if "TECHNIQUE_MAPPING" in str(p) else Path(p))

    report = sc_mod.score_codeflows(gold_path, scanner_path)
    assert "by_technique" in report
    by_tech = report["by_technique"]

    # T1190: 1 TP, 1 FP, 0 FN
    assert "T1190" in by_tech
    assert by_tech["T1190"]["True_Positives"] == 1
    assert by_tech["T1190"]["False_Positives"] == 1
    assert by_tech["T1190"]["False_Negatives"] == 0

    # T1055 and AML.T0010: 0 TP, 0 FP, 1 FN
    assert "T1055" in by_tech
    assert by_tech["T1055"]["True_Positives"] == 0
    assert by_tech["T1055"]["False_Positives"] == 0
    assert by_tech["T1055"]["False_Negatives"] == 1

    assert "AML.T0010" in by_tech
    assert by_tech["AML.T0010"]["True_Positives"] == 0
    assert by_tech["AML.T0010"]["False_Positives"] == 0
    assert by_tech["AML.T0010"]["False_Negatives"] == 1

