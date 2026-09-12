"""Reports scanner recall partitioned by sample depth shape.

See specs/005-interprocedural-depth/contracts/corpus-layout-depth-addendum.md §5.

Why this is a separate tool rather than an addition to evaluate_scanner.py: the corpus's baseline
sink-proximity TP/FP/FN result must stay stable (constitution Principle V), so the comparator is
left untouched and this sits alongside it.

Why per-shape rather than aggregate: a scanner's aggregate recall is dominated by which vulnerability
classes it covers at all. Comparing recall *across depth shapes within the same classes* holds
coverage fixed and isolates one property — whether the scanner follows data across function and file
boundaries. Read `by_class`, not `overall`.
"""
import argparse
import json
import sys
from pathlib import Path, PurePosixPath

# This is the first tool in the repo to reuse another; the others are self-contained. Put the
# repository root on the path so `python tools/recall_by_shape.py ...` works the same way every
# other tool's documented invocation does, not only `python -m`.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.evaluate_scanner import extract_findings_from_sarif, uris_match  # noqa: E402
from tools.technique_mapping import rules_match  # noqa: E402

SHAPES = ("single_function", "interprocedural", "cross_file")

DEFAULT_TOLERANCE = 1


def shape_of_uri(uri: str) -> str:
    """Classifies a sample by its path. Naming carries the shape so a reviewer reads it off a
    directory listing; this function is the machine-readable half of that same convention."""
    parts = PurePosixPath(uri).parts
    if any(p.startswith("vuln_crossfile_") or p.startswith("negative_crossfile_") for p in parts):
        return "cross_file"
    name = PurePosixPath(uri).name
    if name.startswith("vuln_interproc_") or name.startswith("negative_interproc_"):
        return "interprocedural"
    return "single_function"


def _empty_bucket():
    return {"gold": 0, "matched": 0, "alerts": 0}


def _finalize(bucket: dict) -> dict:
    """Recall and Precision are None — not 0.0 — for an empty partition. A corpus with no depth samples has no
    depth recall to report, and reporting zero would read as a failure rather than an absence."""
    gold = bucket["gold"]
    alerts = bucket.get("alerts", 0)
    matched = bucket["matched"]
    fp = max(0, alerts - matched)
    recall = round(matched / gold, 4) if gold else None
    precision = round(matched / alerts, 4) if alerts else None
    return {
        "gold": gold,
        "matched": matched,
        "alerts": alerts,
        "fp": fp,
        "recall": recall,
        "precision": precision,
    }


def recall_by_shape(
    gold_path: str,
    scanner_path: str,
    tolerance: int = DEFAULT_TOLERANCE,
    allow_aliases: bool = False,
) -> dict:
    """Matching semantics are identical to evaluate_scanner.evaluate_scanner: same rule ID (or accepted alias),
    same URI, within the line tolerance, and each gold finding claimed at most once.
    tests/unit/test_recall_by_shape.py asserts the two agree, so they cannot drift."""
    gold_findings = extract_findings_from_sarif(gold_path)
    scanner_findings = extract_findings_from_sarif(scanner_path)

    # Candidate matches: (distance, gold_line, scan_line, scan_idx, gold_idx)
    candidates = []
    for s_idx, s in enumerate(scanner_findings):
        for g_idx, g in enumerate(gold_findings):
            if rules_match(g.rule_id, s.rule_id, allow_aliases=allow_aliases) and uris_match(g.uri, s.uri):
                dist = abs(s.start_line - g.start_line)
                if dist <= tolerance:
                    candidates.append((dist, g.start_line, s.start_line, s_idx, g_idx))

    # Sort candidates by distance (ascending), then gold line, then scan line
    candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4]))

    matched_scan = {}
    matched_gold = set()
    for dist, g_line, s_line, s_idx, g_idx in candidates:
        if s_idx not in matched_scan and g_idx not in matched_gold:
            matched_scan[s_idx] = g_idx
            matched_gold.add(g_idx)
            gold_findings[g_idx].matched = True
            scanner_findings[s_idx].matched = True

    by_shape = {shape: _empty_bucket() for shape in SHAPES}
    by_class: dict = {}
    overall = _empty_bucket()

    for s_idx, scan_find in enumerate(scanner_findings):
        if s_idx in matched_scan:
            g_idx = matched_scan[s_idx]
            shape = shape_of_uri(gold_findings[g_idx].uri)
            rule_id = gold_findings[g_idx].rule_id
        else:
            shape = shape_of_uri(scan_find.uri)
            rule_id = scan_find.rule_id

        buckets = [
            by_shape[shape],
            by_class.setdefault(rule_id, {s: _empty_bucket() for s in SHAPES})[shape],
            overall,
        ]
        for bucket in buckets:
            bucket["alerts"] += 1

    for gold_find in gold_findings:
        shape = shape_of_uri(gold_find.uri)
        buckets = [
            by_shape[shape],
            by_class.setdefault(gold_find.rule_id, {s: _empty_bucket() for s in SHAPES})[shape],
            overall,
        ]
        for bucket in buckets:
            bucket["gold"] += 1
            if gold_find.matched:
                bucket["matched"] += 1

    return {
        "by_shape": {shape: _finalize(by_shape[shape]) for shape in SHAPES},
        "by_class": {
            rule_id: {shape: _finalize(shapes[shape]) for shape in SHAPES}
            for rule_id, shapes in sorted(by_class.items())
        },
        "overall": _finalize(overall),
        "config": {"Line_Tolerance": tolerance},
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Report scanner recall partitioned by sample depth shape"
    )
    parser.add_argument("--gold", required=True)
    parser.add_argument("--scanner", required=True)
    parser.add_argument("--tolerance", type=int, default=DEFAULT_TOLERANCE)
    parser.add_argument(
        "--allow-aliases",
        action="store_true",
        default=False,
        help="Allow known CWE rule aliases when matching findings",
    )
    args = parser.parse_args()

    try:
        result = recall_by_shape(
            args.gold, args.scanner, tolerance=args.tolerance, allow_aliases=args.allow_aliases
        )
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
