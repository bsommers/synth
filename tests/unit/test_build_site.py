"""Unit tests for scripts/build_site.sh (specs/015-ci-benchmark-matrix)."""
import json
import os
from pathlib import Path
import subprocess
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
BUILD_SITE_SCRIPT = REPO_ROOT / "scripts" / "build_site.sh"


def test_build_site_script_exists_and_executable():
    """Verify scripts/build_site.sh exists and has execute permission."""
    assert BUILD_SITE_SCRIPT.exists(), f"Missing {BUILD_SITE_SCRIPT}"
    assert BUILD_SITE_SCRIPT.is_file()
    assert os.access(str(BUILD_SITE_SCRIPT), os.X_OK), "Script must be executable (chmod +x)"


def test_build_site_help():
    """Verify --help and -h flags display usage and exit with 0."""
    for flag in ["--help", "-h"]:
        result = subprocess.run(
            [str(BUILD_SITE_SCRIPT), flag],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
        )
        assert result.returncode == 0
        assert "Synth Static Site & Benchmark Dashboard Builder" in result.stdout
        assert "--output-dir" in result.stdout
        assert "--corpus-dir" in result.stdout
        assert "--scanners-dir" in result.stdout


def test_build_site_unknown_argument():
    """Verify unknown flags fail with non-zero exit code and error message."""
    result = subprocess.run(
        [str(BUILD_SITE_SCRIPT), "--invalid-option"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode != 0
    assert "Unknown argument" in result.stderr


def test_build_site_execution_real_corpus(tmp_path):
    """Verify execution against repository corpus and scanner outputs."""
    site_dir = tmp_path / "site"
    result = subprocess.run(
        [str(BUILD_SITE_SCRIPT), "--output-dir", str(site_dir)],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"build_site.sh failed: {result.stderr}"
    assert site_dir.exists()

    # Verify global multi-language dashboard
    index_html = site_dir / "index.html"
    assert index_html.exists(), "site/index.html must exist"
    index_content = index_html.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in index_content
    assert "Synth" in index_content
    assert (site_dir / "dashboard.html").exists(), "dashboard moves to dashboard.html"
    assert (site_dir / "logo.svg").exists() and (site_dir / "favicon.svg").exists()

    # Verify badges directory
    badges_dir = site_dir / "badges"
    assert badges_dir.exists(), "site/badges directory must exist"
    assert (badges_dir / "corpus-languages.svg").exists()
    assert (badges_dir / "corpus-languages.json").exists()
    assert (badges_dir / "corpus-findings.svg").exists()
    assert (badges_dir / "badges.md").exists()

    # Verify scanner dashboards if scanner outputs exist
    scanners_dir = REPO_ROOT / ".scanners" / "out"
    if scanners_dir.exists() and any(scanners_dir.glob("*python*.sarif.json")):
        assert (site_dir / "dashboard_python.html").exists()


def test_build_site_short_option(tmp_path):
    """Verify -o short flag sets output directory."""
    site_dir = tmp_path / "custom_site"
    result = subprocess.run(
        [str(BUILD_SITE_SCRIPT), "-o", str(site_dir)],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"build_site.sh failed: {result.stderr}"
    assert (site_dir / "index.html").exists()
    assert (site_dir / "badges").exists()


def test_build_site_mock_corpus(tmp_path):
    """Verify site generation with an isolated mock corpus and empty scanners dir."""
    mock_corpus = tmp_path / "mock_corpus"
    py_dir = mock_corpus / "python"
    py_dir.mkdir(parents=True)

    # Minimal gold SARIF ground truth
    gold_data = {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [
            {
                "tool": {"driver": {"name": "synth-gold"}},
                "results": [
                    {
                        "ruleId": "CWE-089",
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "single_function/v01.py"},
                                    "region": {"startLine": 10},
                                }
                            }
                        ],
                    }
                ],
            }
        ],
    }
    (py_dir / "gold.sarif.json").write_text(json.dumps(gold_data), encoding="utf-8")

    empty_scanners = tmp_path / "empty_scanners"
    empty_scanners.mkdir()

    out_site = tmp_path / "mock_site"
    result = subprocess.run(
        [
            str(BUILD_SITE_SCRIPT),
            "--corpus-dir",
            str(mock_corpus),
            "--scanners-dir",
            str(empty_scanners),
            "--output-dir",
            str(out_site),
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"Failed on mock corpus: {result.stderr}"
    assert (out_site / "index.html").exists()
    assert (out_site / "badges").exists()


def test_build_site_with_mock_scanner_results(tmp_path):
    """Verify language-specific comparison dashboard is generated when scanner output is present."""
    mock_corpus = tmp_path / "mock_corpus"
    py_dir = mock_corpus / "python"
    py_dir.mkdir(parents=True)

    gold_sarif = {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [
            {
                "tool": {"driver": {"name": "synth-gold"}},
                "results": [
                    {
                        "ruleId": "CWE-089",
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "single_function/v01.py"},
                                    "region": {"startLine": 10},
                                }
                            }
                        ],
                    }
                ],
            }
        ],
    }
    (py_dir / "gold.sarif.json").write_text(json.dumps(gold_sarif), encoding="utf-8")

    mock_scanners = tmp_path / "mock_scanners"
    mock_scanners.mkdir()
    scanner_sarif = {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [
            {
                "tool": {"driver": {"name": "semgrep"}},
                "results": [
                    {
                        "ruleId": "CWE-089",
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "single_function/v01.py"},
                                    "region": {"startLine": 10},
                                }
                            }
                        ],
                    }
                ],
            }
        ],
    }
    (mock_scanners / "semgrep-python.sarif.json").write_text(json.dumps(scanner_sarif), encoding="utf-8")

    out_site = tmp_path / "mock_scanner_site"
    result = subprocess.run(
        [
            str(BUILD_SITE_SCRIPT),
            "--corpus-dir",
            str(mock_corpus),
            "--scanners-dir",
            str(mock_scanners),
            "--output-dir",
            str(out_site),
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"Failed with mock scanner: {result.stderr}"
    assert (out_site / "index.html").exists()
    assert (out_site / "dashboard_python.html").exists(), "dashboard_python.html must be generated"
    dash_content = (out_site / "dashboard_python.html").read_text(encoding="utf-8")
    assert "Semgrep" in dash_content
