#!/usr/bin/env python3
"""Standard Library Benchmark & Corpus Metric Badge Generator.

Generates standalone SVG vector badges, Shields.io endpoint JSON files (schema v1),
and Markdown documentation snippets for Synth corpus statistics and scanner evaluation metrics.

See specs/015-ci-benchmark-matrix/spec.md and contracts in data-model.md.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import sys
from typing import Any
from xml.sax.saxutils import escape

# Ensure repository root is on sys.path for direct script execution
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

try:
    from tools.evaluate_scanner import evaluate_scanner, extract_findings_from_sarif
    from tools.recall_by_shape import recall_by_shape
    from tools.stats import with_uncertainty
except ImportError:
    # Inline fallback for standard-library standalone execution
    def extract_findings_from_sarif(sarif_path: str) -> list[Any]:
        with open(sarif_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        findings = []
        for run in data.get("runs", []):
            for result in run.get("results", []):
                findings.append(result)
        return findings

    evaluate_scanner = None  # type: ignore
    recall_by_shape = None  # type: ignore
    with_uncertainty = None  # type: ignore

CORE_LANGUAGES = ["c", "cpp", "csharp", "go", "java", "javascript", "php", "python", "rust", "solidity", "typescript", "zig"]
FRAMEWORK_MIRRORS = ["csharp-aspnet", "go-gin", "java-spring", "javascript-express", "python-flask"]

# Color palette thresholds
COLOR_BRIGHTGREEN = "#4c1"
COLOR_GREEN = "#97ca00"
COLOR_YELLOW = "#dfb317"
COLOR_ORANGE = "#fe7d37"
COLOR_RED = "#e05d44"
COLOR_BLUE = "#007ec6"
COLOR_GRAY = "#555"


@dataclass
class Badge:
    """Represents a status badge model."""
    name: str
    label: str
    message: str
    color: str
    ci_95: tuple[float, float] | None = None
    uncertainty: dict[str, Any] | None = None


def get_metric_color(percentage: float) -> str:
    """Returns standard hex color based on percentage threshold scale.

    >= 80% -> #4c1 (brightgreen)
    >= 70% -> #97ca00 (green)
    >= 60% -> #dfb317 (yellow)
    >= 40% -> #fe7d37 (orange)
    < 40%  -> #e05d44 (red)
    """
    pct = percentage * 100.0 if 0.0 < percentage <= 1.0 else percentage
    if pct >= 80.0:
        return COLOR_BRIGHTGREEN
    if pct >= 70.0:
        return COLOR_GREEN
    if pct >= 60.0:
        return COLOR_YELLOW
    if pct >= 40.0:
        return COLOR_ORANGE
    return COLOR_RED


def format_percentage(val: float) -> str:
    """Formats a ratio (0.0-1.0) or percentage (0-100) as a clean string."""
    pct = val * 100.0 if val <= 1.0 else val
    rounded = round(pct, 1)
    if rounded == int(rounded):
        return f"{int(rounded)}%"
    return f"{rounded:.1f}%"


def estimate_text_width(text: str) -> int:
    """Approximates pixel width for 11px DejaVu Sans font."""
    width = 0
    for ch in text:
        if ch in "ijl.,:;!|' ":
            width += 4
        elif ch in "mwMW@#%":
            width += 9
        elif ch.isupper() or ch.isdigit():
            width += 7
        else:
            width += 6
    return max(width, 10)


def render_svg_badge(label: str, message: str, color: str) -> str:
    """Renders a flat SVG badge with rounded container and accessible labels."""
    escaped_label = escape(label, entities={'"': "&quot;", "'": "&apos;"})
    escaped_message = escape(message, entities={'"': "&quot;", "'": "&apos;"})
    escaped_title = f"{escaped_label}: {escaped_message}"

    label_width = estimate_text_width(label) + 12
    message_width = estimate_text_width(message) + 12
    total_width = label_width + message_width
    label_center_x = label_width / 2.0
    message_center_x = label_width + (message_width / 2.0)

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_width}" height="20" '
        f'role="img" aria-label="{escaped_title}">\n'
        f'  <title>{escaped_title}</title>\n'
        f'  <clipPath id="r">\n'
        f'    <rect width="{total_width}" height="20" rx="3" fill="#fff"/>\n'
        f'  </clipPath>\n'
        f'  <g clip-path="url(#r)">\n'
        f'    <rect width="{label_width}" height="20" fill="{COLOR_GRAY}"/>\n'
        f'    <rect x="{label_width}" width="{message_width}" height="20" fill="{color}"/>\n'
        f'  </g>\n'
        f'  <g fill="#fff" text-anchor="middle" font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size="11">\n'
        f'    <text x="{label_center_x:.1f}" y="14">{escaped_label}</text>\n'
        f'    <text x="{message_center_x:.1f}" y="14">{escaped_message}</text>\n'
        f'  </g>\n'
        f'</svg>\n'
    )
    return svg


def generate_shields_json(
    label: str,
    message: str,
    color: str,
    ci_95: tuple[float, float] | None = None,
    uncertainty: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Constructs Shields.io custom endpoint schema v1 payload."""
    payload: dict[str, Any] = {
        "schemaVersion": 1,
        "label": label,
        "message": message,
        "color": color,
    }
    if ci_95 is not None:
        payload["ci_95"] = [round(ci_95[0], 4), round(ci_95[1], 4)]
        payload["ci_low"] = round(ci_95[0], 4)
        payload["ci_high"] = round(ci_95[1], 4)
    if uncertainty is not None:
        payload["uncertainty"] = uncertainty
    return payload


def compute_depth_resilience(shape_res: dict[str, Any]) -> float:
    """Computes depth resilience ratio (interproc + cross-file recall / single-function recall)."""
    by_shape = shape_res.get("by_shape", {})
    single = by_shape.get("single_function", {})
    interproc = by_shape.get("interprocedural", {})
    crossfile = by_shape.get("cross_file", {})

    single_gold = single.get("gold", 0)
    single_matched = single.get("matched", 0)
    single_recall = (single_matched / single_gold) if single_gold > 0 else 0.0

    depth_gold = interproc.get("gold", 0) + crossfile.get("gold", 0)
    depth_matched = interproc.get("matched", 0) + crossfile.get("matched", 0)
    depth_recall = (depth_matched / depth_gold) if depth_gold > 0 else 0.0

    if single_recall > 0.0 and depth_gold > 0:
        return min(1.0, depth_recall / single_recall)
    return 0.0


def compute_corpus_stats(corpus_dir: Path) -> dict[str, Any]:
    """Extracts summary metrics across the Synth corpus directory."""
    if not corpus_dir.is_dir():
        raise FileNotFoundError(f"Corpus directory not found: {corpus_dir}")

    core_found: list[str] = []
    mirrors_found: list[str] = []
    async_found: list[str] = []
    total_findings = 0

    for d in sorted(corpus_dir.iterdir()):
        if not d.is_dir():
            continue
        gold_path = d / "gold.sarif.json"
        if not gold_path.is_file():
            continue

        if d.name in CORE_LANGUAGES:
            core_found.append(d.name)
        elif d.name.startswith("async-"):
            async_found.append(d.name)
        elif d.name in FRAMEWORK_MIRRORS:
            mirrors_found.append(d.name)

        findings = extract_findings_from_sarif(str(gold_path))
        total_findings += len(findings)

    # Count defensive sanitizers
    sanitizers_dir = corpus_dir / "sanitizers"
    total_sanitizers = 0
    if sanitizers_dir.is_dir():
        total_sanitizers = sum(
            1 for p in sanitizers_dir.rglob("*")
            if p.is_file() and not p.name.startswith(".")
        )

    return {
        "core_languages": core_found,
        "framework_mirrors": mirrors_found,
        "async_suites": async_found,
        "total_findings": total_findings,
        "total_sanitizers": total_sanitizers,
    }


def generate_corpus_badges(stats: dict[str, Any]) -> list[Badge]:
    """Builds corpus-level Badges."""
    core_count = len(stats["core_languages"])
    mirror_count = len(stats["framework_mirrors"])
    total_findings = stats["total_findings"]
    total_sanitizers = stats["total_sanitizers"]
    async_count = len(stats.get("async_suites", []))
    msg = f"{core_count} core + {mirror_count} mirrors" + (f" + {async_count} async" if async_count else "")
    return [
        Badge(
            name="corpus-languages",
            label="languages",
            message=msg,
            color=COLOR_BLUE,
        ),
        Badge(
            name="corpus-findings",
            label="gold findings",
            message=str(total_findings),
            color=COLOR_BLUE,
        ),
        Badge(
            name="corpus-sanitizers",
            label="sanitizers",
            message=str(total_sanitizers),
            color=COLOR_BLUE,
        ),
    ]


def find_scanner_sarif_files(
    scanners_dir: Path,
    known_targets: list[str],
) -> dict[tuple[str, str], Path]:
    """Finds SARIF files in scanners_dir, preferring .remapped.sarif.json."""
    if not scanners_dir.is_dir():
        return {}

    candidates: dict[tuple[str, str], dict[str, Path]] = {}
    targets_by_len = sorted(known_targets, key=len, reverse=True)

    for p in sorted(scanners_dir.iterdir()):
        if not p.is_file():
            continue
        name = p.name
        if ".raw." in name or name.endswith("-map.json") or name.endswith(".raw.json"):
            continue

        kind: str | None = None
        stem: str | None = None
        if name.endswith(".remapped.sarif.json"):
            kind = "remapped"
            stem = name[:-len(".remapped.sarif.json")]
        elif name.endswith(".sarif.json"):
            kind = "sarif_json"
            stem = name[:-len(".sarif.json")]
        elif name.endswith(".sarif"):
            kind = "sarif"
            stem = name[:-len(".sarif")]
        else:
            continue

        scanner: str | None = None
        lang: str | None = None
        for t in targets_by_len:
            if stem.endswith(f"-{t}"):
                scanner = stem[:-len(t) - 1]
                lang = t
                break
        if not scanner or not lang:
            parts = stem.rsplit("-", 1)
            if len(parts) == 2 and parts[0] and parts[1]:
                scanner, lang = parts[0], parts[1]
            else:
                continue

        key = (scanner, lang)
        if key not in candidates:
            candidates[key] = {}
        candidates[key][kind] = p

    # Select preferred version per key
    result: dict[tuple[str, str], Path] = {}
    for key, kinds in sorted(candidates.items()):
        chosen = kinds.get("remapped") or kinds.get("sarif_json") or kinds.get("sarif")
        if chosen:
            result[key] = chosen

    return result


def evaluate_scanners(
    corpus_dir: Path,
    scanners_dir: Path,
) -> list[tuple[str, str, dict[str, Any]]]:
    """Evaluates all discovered scanner outputs against corpus gold files."""
    if evaluate_scanner is None or recall_by_shape is None:
        return []

    known_targets = [d.name for d in corpus_dir.iterdir() if d.is_dir() and (d / "gold.sarif.json").is_file()]
    scanner_files = find_scanner_sarif_files(scanners_dir, known_targets)

    results = []
    for (scanner, lang), sarif_path in scanner_files.items():
        gold_path = corpus_dir / lang / "gold.sarif.json"
        if not gold_path.is_file():
            continue

        eval_res = evaluate_scanner(str(gold_path), str(sarif_path))
        metrics = eval_res["metrics"]
        shape_res = recall_by_shape(str(gold_path), str(sarif_path))
        resilience = compute_depth_resilience(shape_res)
        uncertainty = with_uncertainty(metrics) if with_uncertainty is not None else {}
        p_u = uncertainty.get("Precision", {})
        r_u = uncertainty.get("Recall", {})
        f1_u = uncertainty.get("F1_Score", {})

        results.append((
            scanner,
            lang,
            {
                "precision": metrics.get("Precision", 0.0),
                "recall": metrics.get("Recall", 0.0),
                "f1": metrics.get("F1_Score", 0.0),
                "resilience": resilience,
                "precision_ci": (p_u.get("ci_low"), p_u.get("ci_high")) if "ci_low" in p_u else None,
                "recall_ci": (r_u.get("ci_low"), r_u.get("ci_high")) if "ci_low" in r_u else None,
                "f1_ci": (f1_u.get("ci_low"), f1_u.get("ci_high")) if "ci_low" in f1_u else None,
                "uncertainty": uncertainty,
            },
        ))

    return results


def generate_scanner_badges(
    eval_results: list[tuple[str, str, dict[str, Any]]],
    include_ci: bool = False,
) -> list[Badge]:
    """Generates precision, recall, f1, and resilience badges for each scanner result."""
    badges = []
    for scanner, lang, metrics in eval_results:
        p = metrics["precision"]
        r = metrics["recall"]
        f1 = metrics["f1"]
        res = metrics["resilience"]
        p_ci = metrics.get("precision_ci")
        r_ci = metrics.get("recall_ci")
        f1_ci = metrics.get("f1_ci")
        u = metrics.get("uncertainty", {})

        p_msg = format_percentage(p)
        r_msg = format_percentage(r)
        f1_msg = format_percentage(f1)
        res_msg = format_percentage(res)

        badges.extend([
            Badge(
                name=f"{scanner}-{lang}-precision",
                label=f"{scanner} precision",
                message=p_msg,
                color=get_metric_color(p),
                ci_95=p_ci,
                uncertainty=u.get("Precision"),
            ),
            Badge(
                name=f"{scanner}-{lang}-recall",
                label=f"{scanner} recall",
                message=r_msg,
                color=get_metric_color(r),
                ci_95=r_ci,
                uncertainty=u.get("Recall"),
            ),
            Badge(
                name=f"{scanner}-{lang}-f1",
                label=f"{scanner} f1",
                message=f1_msg,
                color=get_metric_color(f1),
                ci_95=f1_ci,
                uncertainty=u.get("F1_Score"),
            ),
            Badge(
                name=f"{scanner}-{lang}-resilience",
                label=f"{scanner} resilience",
                message=res_msg,
                color=get_metric_color(res),
            ),
        ])

        if include_ci and p_ci and p_ci[0] is not None and p_ci[1] is not None:
            badges.append(
                Badge(
                    name=f"{scanner}-{lang}-precision-ci",
                    label=f"{scanner} precision (95% CI)",
                    message=f"{p_msg} [{format_percentage(p_ci[0])}, {format_percentage(p_ci[1])}]",
                    color=get_metric_color(p),
                    ci_95=p_ci,
                    uncertainty=u.get("Precision"),
                )
            )
        if include_ci and r_ci and r_ci[0] is not None and r_ci[1] is not None:
            badges.append(
                Badge(
                    name=f"{scanner}-{lang}-recall-ci",
                    label=f"{scanner} recall (95% CI)",
                    message=f"{r_msg} [{format_percentage(r_ci[0])}, {format_percentage(r_ci[1])}]",
                    color=get_metric_color(r),
                    ci_95=r_ci,
                    uncertainty=u.get("Recall"),
                )
            )
        if include_ci and f1_ci and f1_ci[0] is not None and f1_ci[1] is not None:
            badges.append(
                Badge(
                    name=f"{scanner}-{lang}-f1-ci",
                    label=f"{scanner} f1 (95% CI)",
                    message=f"{f1_msg} [{format_percentage(f1_ci[0])}, {format_percentage(f1_ci[1])}]",
                    color=get_metric_color(f1),
                    ci_95=f1_ci,
                    uncertainty=u.get("F1_Score"),
                )
            )
    return badges


def generate_badges_markdown(
    corpus_badges: list[Badge],
    scanner_results: list[tuple[str, str, dict[str, Any]]],
) -> str:
    """Creates a comprehensive badges.md documentation file with preview tables."""
    lines = [
        "# Synth Benchmark Badges",
        "",
        "Collection of status and benchmark badges generated for the Synth vulnerability corpus and static analysis scanners.",
        "",
        "## Corpus Statistics",
        "",
        "| Metric | Badge Preview | Markdown Snippet |",
        "|---|---|---|",
    ]

    for b in corpus_badges:
        lines.append(f"| {b.label.title()} | ![{b.label}]({b.name}.svg) | `![{b.label}](badges/{b.name}.svg)` |")

    if scanner_results:
        lines.extend([
            "",
            "## Scanner Performance Metrics",
            "",
            "| Scanner | Target | Precision | Recall | F1 Score | Depth Resilience |",
            "|---|---|---|---|---|---|",
        ])
        for scanner, lang, metrics in scanner_results:
            p_badge = f"![{scanner} precision]({scanner}-{lang}-precision.svg)"
            r_badge = f"![{scanner} recall]({scanner}-{lang}-recall.svg)"
            f1_badge = f"![{scanner} f1]({scanner}-{lang}-f1.svg)"
            res_badge = f"![{scanner} resilience]({scanner}-{lang}-resilience.svg)"
            lines.append(f"| `{scanner}` | `{lang}` | {p_badge} | {r_badge} | {f1_badge} | {res_badge} |")

    lines.extend([
        "",
        "## Shields.io JSON Endpoints",
        "",
        "Shields.io custom endpoints schema v1 compatible JSON endpoints are generated alongside SVGs:",
        "```",
        "https://img.shields.io/endpoint?url=https://<domain>/badges/<badge-name>.json",
        "```",
        "",
    ])

    return "\n".join(lines)


def write_badges(
    badges: list[Badge],
    output_dir: Path,
    fmt: str,
    markdown_content: str | None = None,
) -> list[Path]:
    """Writes requested badge artifacts (svg, json, markdown) to disk."""
    output_dir.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []

    for b in badges:
        if fmt in ("svg", "all"):
            svg_path = output_dir / f"{b.name}.svg"
            svg_path.write_text(render_svg_badge(b.label, b.message, b.color), encoding="utf-8")
            created.append(svg_path)

        if fmt in ("json", "all"):
            json_path = output_dir / f"{b.name}.json"
            payload = generate_shields_json(b.label, b.message, b.color, ci_95=b.ci_95, uncertainty=b.uncertainty)
            json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
            created.append(json_path)

    if fmt in ("markdown", "all") and markdown_content is not None:
        md_path = output_dir / "badges.md"
        md_path.write_text(markdown_content, encoding="utf-8")
        created.append(md_path)

    return created


def main(argv: list[str] | None = None) -> int:
    """CLI Entry point for badge generation."""
    parser = argparse.ArgumentParser(
        description="Generate standalone SVG badges and Shields.io JSON endpoints for Synth"
    )
    parser.add_argument(
        "--corpus-dir",
        default="corpus",
        help="Path to Synth corpus directory (default: corpus)",
    )
    parser.add_argument(
        "--scanners-dir",
        default=".scanners/out",
        help="Path to scanner evaluation outputs directory (default: .scanners/out)",
    )
    parser.add_argument(
        "--output-dir",
        default="badges",
        help="Destination directory for generated badges (default: badges)",
    )
    parser.add_argument(
        "--format",
        choices=["svg", "json", "markdown", "all"],
        default="all",
        help="Output format to generate: svg, json, markdown, or all (default: all)",
    )
    parser.add_argument(
        "--include-ci",
        action="store_true",
        help="Generate dedicated confidence interval badges and formatting",
    )

    args = parser.parse_args(argv)

    corpus_dir = Path(args.corpus_dir)
    if not corpus_dir.is_dir():
        print(f"Error: Corpus directory not found: {args.corpus_dir}", file=sys.stderr)
        return 1

    scanners_dir = Path(args.scanners_dir)
    output_dir = Path(args.output_dir)

    # 1. Corpus stats & badges
    corpus_stats = compute_corpus_stats(corpus_dir)
    corpus_badges = generate_corpus_badges(corpus_stats)

    # 2. Scanner metrics & badges (if scanners output available)
    scanner_results = []
    scanner_badges: list[Badge] = []
    if scanners_dir.is_dir():
        scanner_results = evaluate_scanners(corpus_dir, scanners_dir)
        scanner_badges = generate_scanner_badges(scanner_results, include_ci=args.include_ci)
    else:
        print(f"Notice: Scanners directory '{scanners_dir}' does not exist. Skipping scanner badges.")

    all_badges = corpus_badges + scanner_badges
    md_content = generate_badges_markdown(corpus_badges, scanner_results)

    # 3. Write files
    created = write_badges(all_badges, output_dir, args.format, md_content)
    print(f"Successfully generated {len(created)} badge artifacts in '{output_dir.resolve()}'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
