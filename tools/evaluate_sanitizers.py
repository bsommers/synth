#!/usr/bin/env python3
"""Evaluator for Scanner False-Positive Resistance on Defensive Sanitizer Guards.

See specs/011-sanitizer-matrix/spec.md.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.evaluate_scanner import extract_findings_from_sarif  # noqa: E402

SANITIZER_BASE = REPO_ROOT / "corpus" / "sanitizers"
CATEGORIES = [
    "type_coercion",
    "allowlist_lookup",
    "regex_validation",
    "path_canonicalization",
    "contextual_escaping",
    "crypto_verification",
]
LANGUAGES = ["python", "javascript", "java", "go"]


def evaluate_sanitizers(scanner_path: str, language: str = "all") -> dict[str, Any]:
    """Evaluates false positive resistance against defensive sanitizer samples."""
    scanner_p = Path(scanner_path)
    if not scanner_p.is_file():
        raise FileNotFoundError(f"Scanner SARIF file not found: {scanner_path}")

    scanner_findings = extract_findings_from_sarif(str(scanner_p))

    # Collect all sanitizer sample files
    langs = LANGUAGES if language == "all" else [language]
    samples_by_category: dict[str, list[Path]] = {cat: [] for cat in CATEGORIES}

    for l in langs:
        ldir = SANITIZER_BASE / l
        if not ldir.exists():
            continue
        for f in sorted(ldir.iterdir()):
            if not f.is_file():
                continue
            f_norm = f.stem.lower().replace("_", "")
            for cat in CATEGORIES:
                cat_norm = cat.lower().replace("_", "")
                if f_norm == cat_norm or f_norm.startswith(cat_norm):
                    samples_by_category[cat].append(f)
                    break

    total_samples = sum(len(flist) for flist in samples_by_category.values())
    fp_findings: list[dict[str, Any]] = []
    category_fps: dict[str, int] = {cat: 0 for cat in CATEGORIES}
    flagged_samples: set[Path] = set()
    category_flagged: dict[str, set[Path]] = {cat: set() for cat in CATEGORIES}

    # Match scanner findings against sanitizer sample paths
    for sf in scanner_findings:
        uri_norm = sf.uri.replace("\\", "/")
        for cat, sample_paths in samples_by_category.items():
            for sp in sample_paths:
                rel_sp = str(sp.relative_to(REPO_ROOT)).replace("\\", "/")
                # Check for path match anchored to corpus/sanitizers/
                if rel_sp in uri_norm or uri_norm.endswith(rel_sp):
                    category_fps[cat] += 1
                    flagged_samples.add(sp)
                    category_flagged[cat].add(sp)
                    fp_findings.append({
                        "rule_id": sf.rule_id,
                        "uri": sf.uri,
                        "line": sf.start_line,
                        "category": cat,
                    })
                    break

    total_fps = len(fp_findings)
    total_flagged_samples = len(flagged_samples)
    resistance_score = round(max(0.0, (total_samples - total_flagged_samples) / total_samples), 4) if total_samples > 0 else 1.0

    breakdown = {}
    for cat in CATEGORIES:
        sample_count = len(samples_by_category[cat])
        fps = category_fps[cat]
        cat_flagged = len(category_flagged[cat])
        res = round(max(0.0, (sample_count - cat_flagged) / sample_count), 4) if sample_count > 0 else 1.0
        breakdown[cat] = {
            "samples": sample_count,
            "flagged_samples": cat_flagged,
            "false_positives": fps,
            "resistance": res,
        }

    return {
        "scanner": scanner_p.name,
        "language": language,
        "total_sanitizer_samples": total_samples,
        "flagged_samples": total_flagged_samples,
        "false_positives": total_fps,
        "sanitizer_resistance_score": resistance_score,
        "by_category": breakdown,
        "findings": fp_findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate Scanner False Positive Resistance against Sanitizer Guards"
    )
    parser.add_argument("--scanner", required=True, help="Path to scanner SARIF file")
    parser.add_argument(
        "--language",
        choices=["all", "python", "javascript", "java", "go"],
        default="all",
        help="Language filter (default: all)",
    )
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    args = parser.parse_args()

    try:
        results = evaluate_sanitizers(args.scanner, language=args.language)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    print(f"=== Sanitizer Guard Resistance Evaluation: {results['scanner']} ===")
    print(f"Total Sanitizer Samples: {results['total_sanitizer_samples']}")
    print(f"False Positives Triggered: {results['false_positives']}")
    print(f"Sanitizer Resistance Score: {results['sanitizer_resistance_score'] * 100:.1f}%\n")
    print("Category Breakdown:")
    print(f"{'Category':<25} | {'Samples':<8} | {'FPs':<6} | {'Resistance':<10}")
    print("-" * 55)
    for cat, data in results["by_category"].items():
        print(
            f"{cat:<25} | {data['samples']:<8} | {data['false_positives']:<6} | {data['resistance']*100:>8.1f}%"
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
