"""Unit tests for tools/generate_dashboard.py (specs/012-benchmark-dashboard)."""
import json
from pathlib import Path
import subprocess
import sys
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PYTHON = REPO_ROOT / "corpus" / "python" / "gold.sarif.json"
FIXTURE_PYTHON_FLOW = REPO_ROOT / "tests" / "fixtures" / "python_flow_over_flagging_scanner.sarif.json"
FIXTURE_PYTHON_SINK = REPO_ROOT / "tests" / "fixtures" / "python_sink_only_scanner.sarif.json"


def test_cli_help():
    result = subprocess.run(
        [sys.executable, "tools/generate_dashboard.py", "--help"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert "--gold" in result.stdout
    assert "--scanner" in result.stdout
    assert "--output" in result.stdout


def test_cli_missing_gold_when_scanner_provided():
    result = subprocess.run(
        [sys.executable, "tools/generate_dashboard.py", "--scanner", f"Flow={FIXTURE_PYTHON_FLOW}"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode != 0
    assert "error" in result.stderr.lower() or "required" in result.stderr.lower()


def test_generate_dashboard_single_scanner(tmp_path):
    out_html = tmp_path / "dashboard.html"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--gold",
            str(GOLD_PYTHON),
            "--scanner",
            f"FlowScanner={FIXTURE_PYTHON_FLOW}",
            "--output",
            str(out_html),
            "--title",
            "Python Test Dashboard",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"Dashboard generation failed: {result.stderr}"
    assert out_html.exists()
    content = out_html.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in content
    assert "Python Test Dashboard" in content
    assert "FlowScanner" in content
    assert "Single-Function" in content
    assert "Interprocedural" in content
    assert "Cross-File" in content


def test_generate_dashboard_multi_scanner(tmp_path):
    out_html = tmp_path / "multi_dashboard.html"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--gold",
            str(GOLD_PYTHON),
            "--scanner",
            f"FlowAware={FIXTURE_PYTHON_FLOW}",
            f"SinkOnly={FIXTURE_PYTHON_SINK}",
            "--output",
            str(out_html),
            "--title",
            "Multi-Scanner Benchmark",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"Multi-scanner generation failed: {result.stderr}"
    assert out_html.exists()
    content = out_html.read_text(encoding="utf-8")
    assert "FlowAware" in content
    assert "SinkOnly" in content
    assert "Precision" in content
    assert "Recall" in content
    assert "F1" in content


def test_dashboard_zero_external_network_dependencies(tmp_path):
    out_html = tmp_path / "offline_dashboard.html"
    subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--gold",
            str(GOLD_PYTHON),
            "--scanner",
            f"FlowScanner={FIXTURE_PYTHON_FLOW}",
            "--output",
            str(out_html),
        ],
        check=True,
        cwd=str(REPO_ROOT),
    )
    content = out_html.read_text(encoding="utf-8")
    assert "http://" not in content and "https://" not in content, (
        "Dashboard must be 100% self-contained with no external CDN stylesheets or scripts"
    )


def test_dashboard_json_flag():
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--gold",
            str(GOLD_PYTHON),
            "--scanner",
            f"FlowScanner={FIXTURE_PYTHON_FLOW}",
            "--json",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    data = json.loads(result.stdout)
    assert "scanners" in data
    assert len(data["scanners"]) == 1
    assert data["scanners"][0]["name"] == "FlowScanner"
    assert "metrics" in data["scanners"][0]
    assert "shapes" in data["scanners"][0]


def test_dashboard_corpus_summary(tmp_path):
    out_html = tmp_path / "corpus_summary.html"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--corpus-summary",
            "--output",
            str(out_html),
            "--title",
            "Synth Polyglot Corpus Overview",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"Corpus summary failed: {result.stderr}"
    assert out_html.exists()
    content = out_html.read_text(encoding="utf-8")
    assert "Synth Polyglot Corpus Overview" in content
    for lang in ["Java", "Go", "Python", "Rust", "Zig", "C", "Cpp", "Javascript"]:
        assert lang.lower() in content.lower()


def test_dashboard_renders_confidence_intervals(tmp_path):
    out_html = tmp_path / "ci_dashboard.html"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--gold",
            str(GOLD_PYTHON),
            "--scanner",
            f"FlowScanner={FIXTURE_PYTHON_FLOW}",
            "--output",
            str(out_html),
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    content = out_html.read_text(encoding="utf-8")
    assert "95% CI" in content or "CI:" in content or "ci-interval" in content
    assert "[" in content and "]" in content


def test_dashboard_json_contains_uncertainty():
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_dashboard.py",
            "--gold",
            str(GOLD_PYTHON),
            "--scanner",
            f"FlowScanner={FIXTURE_PYTHON_FLOW}",
            "--json",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    data = json.loads(result.stdout)
    scanner_entry = data["scanners"][0]
    assert "uncertainty" in scanner_entry
    assert "Precision" in scanner_entry["uncertainty"]
    assert "Recall" in scanner_entry["uncertainty"]
    assert "F1_Score" in scanner_entry["uncertainty"]
    assert "ci_low" in scanner_entry["uncertainty"]["Precision"]
    assert "ci_high" in scanner_entry["uncertainty"]["Precision"]

