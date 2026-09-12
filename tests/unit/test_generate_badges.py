"""Unit tests for tools/generate_badges.py (specs/015-ci-benchmark-matrix)."""
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Delayed import in tests or directly if tools/generate_badges.py exists
try:
    from tools.generate_badges import (
        COLOR_BRIGHTGREEN,
        COLOR_GREEN,
        COLOR_YELLOW,
        COLOR_ORANGE,
        COLOR_RED,
        COLOR_BLUE,
        get_metric_color,
        format_percentage,
        estimate_text_width,
        render_svg_badge,
        generate_shields_json,
        compute_depth_resilience,
        compute_corpus_stats,
        generate_scanner_badges,
        Badge,
        CORE_LANGUAGES,
        main,
    )
except ImportError:
    pass


def test_color_thresholds():
    """Verify standard color thresholds for percentage metrics."""
    # >= 80% -> brightgreen
    assert get_metric_color(100.0) == COLOR_BRIGHTGREEN
    assert get_metric_color(85.0) == COLOR_BRIGHTGREEN
    assert get_metric_color(80.0) == COLOR_BRIGHTGREEN

    # >= 70% and < 80% -> green
    assert get_metric_color(79.9) == COLOR_GREEN
    assert get_metric_color(75.0) == COLOR_GREEN
    assert get_metric_color(70.0) == COLOR_GREEN

    # >= 60% and < 70% -> yellow
    assert get_metric_color(69.9) == COLOR_YELLOW
    assert get_metric_color(65.0) == COLOR_YELLOW
    assert get_metric_color(60.0) == COLOR_YELLOW

    # >= 40% and < 60% -> orange
    assert get_metric_color(59.9) == COLOR_ORANGE
    assert get_metric_color(50.0) == COLOR_ORANGE
    assert get_metric_color(40.0) == COLOR_ORANGE

    # < 40% -> red
    assert get_metric_color(39.9) == COLOR_RED
    assert get_metric_color(15.0) == COLOR_RED
    assert get_metric_color(0.0) == COLOR_RED

    # Support 0.0 - 1.0 fraction scale as well
    assert get_metric_color(0.85) == COLOR_BRIGHTGREEN
    assert get_metric_color(0.80) == COLOR_BRIGHTGREEN
    assert get_metric_color(0.75) == COLOR_GREEN
    assert get_metric_color(0.65) == COLOR_YELLOW
    assert get_metric_color(0.45) == COLOR_ORANGE
    assert get_metric_color(0.20) == COLOR_RED


def test_format_percentage():
    """Verify clean percentage string formatting."""
    assert format_percentage(1.0) == "100%"
    assert format_percentage(0.8) == "80%"
    assert format_percentage(0.0) == "0%"
    assert format_percentage(0.8824) == "88.2%"
    assert format_percentage(0.0351) == "3.5%"
    assert format_percentage(85.0) == "85%"
    assert format_percentage(85.5) == "85.5%"


def test_svg_rendering_valid_xml():
    """Verify rendered SVG is well-formed XML with expected attributes."""
    svg = render_svg_badge("test-label", "85%", COLOR_BRIGHTGREEN)

    # Valid XML check
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert root.attrib["role"] == "img"
    assert root.attrib["aria-label"] == "test-label: 85%"

    # Elements & attributes
    assert 'rx="3"' in svg
    assert "DejaVu Sans,Verdana,Geneva,sans-serif" in svg
    assert 'font-size="11"' in svg
    assert COLOR_BRIGHTGREEN in svg
    assert "test-label" in svg
    assert "85%" in svg


def test_svg_escape_handling():
    """Verify special XML characters in label and message are safely escaped."""
    label = "Scanner <&> 'Test'"
    message = '90% "pass" & <safe>'
    svg = render_svg_badge(label, message, COLOR_GREEN)

    # Must parse without XML syntax errors
    root = ET.fromstring(svg)
    assert root.attrib["aria-label"] == f"{label}: {message}"

    # Raw SVG must have entities escaped
    assert "<&>" not in svg
    assert "&amp;" in svg
    assert "&lt;" in svg
    assert "&gt;" in svg


def test_shields_json_schema():
    """Verify Shields.io JSON endpoint schema v1 compliance."""
    data = generate_shields_json("languages", "9 core + 5 mirrors", COLOR_BLUE)
    assert data["schemaVersion"] == 1
    assert data["label"] == "languages"
    assert data["message"] == "9 core + 5 mirrors"
    assert data["color"] == COLOR_BLUE

    # Check serialization
    dumped = json.dumps(data)
    loaded = json.loads(dumped)
    assert loaded == data


def test_depth_resilience_computation():
    """Verify depth resilience ratio calculation."""
    # High resilience: depth recall equals single-function recall
    shape_perfect = {
        "by_shape": {
            "single_function": {"gold": 10, "matched": 8},  # 0.8
            "interprocedural": {"gold": 5, "matched": 4},
            "cross_file": {"gold": 5, "matched": 4},        # depth = 8/10 = 0.8 -> 1.0 ratio
        }
    }
    assert compute_depth_resilience(shape_perfect) == 1.0

    # Partial degradation: depth recall is half of single-function recall
    shape_half = {
        "by_shape": {
            "single_function": {"gold": 10, "matched": 8},  # 0.8
            "interprocedural": {"gold": 5, "matched": 2},
            "cross_file": {"gold": 5, "matched": 2},        # depth = 4/10 = 0.4 -> 0.5 ratio
        }
    }
    assert pytest.approx(compute_depth_resilience(shape_half), 0.001) == 0.5

    # Zero depth recall (drops at boundary)
    shape_zero_depth = {
        "by_shape": {
            "single_function": {"gold": 10, "matched": 6},  # 0.6
            "interprocedural": {"gold": 5, "matched": 0},
            "cross_file": {"gold": 5, "matched": 0},        # depth = 0
        }
    }
    assert compute_depth_resilience(shape_zero_depth) == 0.0

    # Edge cases: no single findings, no depth gold
    assert compute_depth_resilience({}) == 0.0
    assert compute_depth_resilience({"by_shape": {}}) == 0.0


def test_compute_corpus_stats():
    """Verify corpus statistics computation against live repository."""
    stats = compute_corpus_stats(REPO_ROOT / "corpus")
    assert len(stats["core_languages"]) == len(CORE_LANGUAGES)
    assert len(stats["framework_mirrors"]) == 5
    assert stats["total_findings"] >= 690
    assert stats["total_sanitizers"] == 24


def test_cli_help():
    """Verify CLI --help flag output and options."""
    result = subprocess.run(
        [sys.executable, "tools/generate_badges.py", "--help"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert "--corpus-dir" in result.stdout
    assert "--scanners-dir" in result.stdout
    assert "--output-dir" in result.stdout
    assert "--format" in result.stdout


def test_cli_file_output_all(tmp_path):
    """Verify full end-to-end badge generation producing svg, json, and markdown."""
    out_dir = tmp_path / "badges"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_badges.py",
            "--corpus-dir",
            str(REPO_ROOT / "corpus"),
            "--scanners-dir",
            str(REPO_ROOT / ".scanners" / "out"),
            "--output-dir",
            str(out_dir),
            "--format",
            "all",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, f"Error: {result.stderr}"
    assert out_dir.exists()

    # Verify corpus badges
    for name in ["corpus-languages", "corpus-findings", "corpus-sanitizers"]:
        svg_file = out_dir / f"{name}.svg"
        json_file = out_dir / f"{name}.json"
        assert svg_file.exists(), f"Missing {svg_file}"
        assert json_file.exists(), f"Missing {json_file}"
        # Parse XML & JSON
        ET.fromstring(svg_file.read_text(encoding="utf-8"))
        j_data = json.loads(json_file.read_text(encoding="utf-8"))
        assert j_data["schemaVersion"] == 1

    # Verify badges.md
    md_file = out_dir / "badges.md"
    assert md_file.exists()
    md_content = md_file.read_text(encoding="utf-8")
    assert "# Synth Benchmark Badges" in md_content
    assert "corpus-languages.svg" in md_content

    # If scanners exist, verify scanner badges
    scanners_out = REPO_ROOT / ".scanners" / "out"
    if scanners_out.exists() and any(scanners_out.glob("*.sarif.json")):
        assert (out_dir / "semgrep-python-precision.svg").exists()
        assert (out_dir / "semgrep-python-precision.json").exists()


def test_cli_format_filter(tmp_path):
    """Verify --format filters output file types."""
    # SVG only
    svg_dir = tmp_path / "svg_only"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_badges.py",
            "--corpus-dir",
            str(REPO_ROOT / "corpus"),
            "--output-dir",
            str(svg_dir),
            "--format",
            "svg",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert (svg_dir / "corpus-languages.svg").exists()
    assert not (svg_dir / "corpus-languages.json").exists()
    assert not (svg_dir / "badges.md").exists()

    # JSON only
    json_dir = tmp_path / "json_only"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_badges.py",
            "--corpus-dir",
            str(REPO_ROOT / "corpus"),
            "--output-dir",
            str(json_dir),
            "--format",
            "json",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert not (json_dir / "corpus-languages.svg").exists()
    assert (json_dir / "corpus-languages.json").exists()
    assert not (json_dir / "badges.md").exists()


def test_cli_missing_scanners_dir_graceful(tmp_path):
    """Verify generator succeeds even if scanners directory is missing (PR CI mode)."""
    out_dir = tmp_path / "badges"
    missing_scanners = tmp_path / "non_existent_scanners"
    result = subprocess.run(
        [
            sys.executable,
            "tools/generate_badges.py",
            "--corpus-dir",
            str(REPO_ROOT / "corpus"),
            "--scanners-dir",
            str(missing_scanners),
            "--output-dir",
            str(out_dir),
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0
    assert (out_dir / "corpus-languages.svg").exists()


def test_shields_json_with_uncertainty():
    """Verify Shields.io JSON endpoint payload supports confidence interval metadata."""
    payload = generate_shields_json(
        "precision",
        "80.0%",
        COLOR_BRIGHTGREEN,
        ci_95=(0.65, 0.90),
        uncertainty={"ci_low": 0.65, "ci_high": 0.90, "method": "wilson"},
    )
    assert payload["label"] == "precision"
    assert payload["message"] == "80.0%"
    assert "ci_95" in payload
    assert payload["ci_95"] == [0.65, 0.90]
    assert "uncertainty" in payload
    assert payload["uncertainty"]["ci_low"] == 0.65


def test_scanner_badges_with_confidence_intervals():
    """Verify scanner badges can include confidence bounds and uncertainty metadata."""
    eval_results = [
        (
            "test_scanner",
            "python",
            {
                "precision": 0.80,
                "recall": 0.60,
                "f1": 0.6857,
                "resilience": 0.75,
                "precision_ci": (0.65, 0.90),
                "recall_ci": (0.45, 0.73),
                "f1_ci": (0.55, 0.80),
                "uncertainty": {
                    "level": 0.95,
                    "Precision": {"ci_low": 0.65, "ci_high": 0.90},
                    "Recall": {"ci_low": 0.45, "ci_high": 0.73},
                    "F1_Score": {"ci_low": 0.55, "ci_high": 0.80},
                },
            },
        )
    ]
    badges = generate_scanner_badges(eval_results, include_ci=True)
    # Check that CI badges or messages with CI are present
    names = [b.name for b in badges]
    assert "test_scanner-python-precision" in names
    assert any("test_scanner-python-precision-ci" == b.name or "[" in b.message for b in badges)

