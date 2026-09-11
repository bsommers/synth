"""Unit tests for run_dashboard.sh helper script."""
from pathlib import Path
import subprocess
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPT_PATH = REPO_ROOT / "run_dashboard.sh"


def test_script_exists_and_executable():
    assert SCRIPT_PATH.exists()
    assert SCRIPT_PATH.is_file()
    # Check executable bit
    import os
    assert os.access(str(SCRIPT_PATH), os.X_OK)


def test_script_help():
    result = subprocess.run(
        [str(SCRIPT_PATH), "help"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert "Synth Benchmark Dashboard Generator" in result.stdout
    assert "corpus" in result.stdout
    assert "python" in result.stdout
    assert "sanitizers" in result.stdout


def test_script_corpus_generation(tmp_path):
    out_html = tmp_path / "dashboard_corpus.html"
    result = subprocess.run(
        [str(SCRIPT_PATH), "corpus", str(out_html)],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert out_html.exists()
    content = out_html.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in content
    assert "Corpus" in content


def test_script_python_generation(tmp_path):
    scanners_dir = REPO_ROOT / ".scanners" / "out"
    if not scanners_dir.exists() or not any(scanners_dir.glob("*python*.sarif.json")):
        pytest.skip("No python scanner outputs found under .scanners/out")
    out_html = tmp_path / "dashboard_python.html"
    result = subprocess.run(
        [str(SCRIPT_PATH), "python", str(out_html)],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert out_html.exists()
    content = out_html.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in content
    assert "Flowscope" in content


def test_script_sanitizers():
    scanners_dir = REPO_ROOT / ".scanners" / "out"
    cmd = [str(SCRIPT_PATH), "sanitizers"]
    if not scanners_dir.exists() or not any(scanners_dir.glob("*.sarif.json")):
        fixture = REPO_ROOT / "corpus" / "python" / "gold.sarif.json"
        cmd.extend(["--scanner", str(fixture)])
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert "Sanitizer Guard Resistance Evaluation" in result.stdout
