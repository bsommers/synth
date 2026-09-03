"""Gold-vs-scanner SARIF comparator CLI. See contracts/cli-evaluate.md."""
import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List


@dataclass
class VulnerabilityLocation:
    rule_id: str
    uri: str
    start_line: int
    matched: bool = field(default=False, compare=False)


def extract_findings_from_sarif(sarif_path: str) -> List[VulnerabilityLocation]:
    """Parses a SARIF file and extracts the physical locations of all findings."""
    with open(sarif_path, "r", encoding="utf-8") as f:
        sarif_data = json.load(f)

    findings = []
    for run in sarif_data.get("runs", []):
        for result in run.get("results", []):
            rule_id = result.get("ruleId", "UNKNOWN")
            for loc in result.get("locations", []):
                phys_loc = loc.get("physicalLocation", {})
                uri = phys_loc.get("artifactLocation", {}).get("uri", "")
                region = phys_loc.get("region", {})
                start_line = region.get("startLine", 0)
                if uri:
                    findings.append(VulnerabilityLocation(rule_id, uri, start_line))

    findings.sort(key=lambda f: (f.uri, f.start_line, f.rule_id))
    return findings


def evaluate_scanner(gold_path: str, scanner_path: str, tolerance: int = 3) -> dict:
    """Compares scanner SARIF against the gold standard.

    A match requires identical rule IDs, identical URIs, and proximity within the line
    tolerance. Each gold finding matches at most one scanner finding.
    """
    gold_findings = extract_findings_from_sarif(gold_path)
    scanner_findings = extract_findings_from_sarif(scanner_path)

    tp = 0
    fp = 0

    for scan_find in scanner_findings:
        match_found = False
        for gold_find in gold_findings:
            if gold_find.matched:
                continue
            if (
                scan_find.rule_id == gold_find.rule_id
                and scan_find.uri == gold_find.uri
                and abs(scan_find.start_line - gold_find.start_line) <= tolerance
            ):
                match_found = True
                gold_find.matched = True
                break
        if match_found:
            tp += 1
        else:
            fp += 1

    fn = sum(1 for g in gold_findings if not g.matched)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

    return {
        "metrics": {
            "True_Positives": tp,
            "False_Positives": fp,
            "False_Negatives": fn,
            "Precision": round(precision, 4),
            "Recall": round(recall, 4),
            "F1_Score": round(f1_score, 4),
        },
        "config": {
            "Line_Tolerance": tolerance,
            "Total_Ground_Truth": len(gold_findings),
            "Total_Scanner_Alerts": len(scanner_findings),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate Scanner SARIF against Gold Standard")
    parser.add_argument("--gold", required=True, help="Path to gold_standard.sarif")
    parser.add_argument("--scanner", required=True, help="Path to scanner_output.sarif")
    parser.add_argument("--tolerance", type=int, default=3, help="Line number tolerance window")
    args = parser.parse_args()

    if not Path(args.gold).exists() or not Path(args.scanner).exists():
        print("Error: One or both SARIF files do not exist.", file=sys.stderr)
        return 1

    try:
        results = evaluate_scanner(args.gold, args.scanner, args.tolerance)
    except (json.JSONDecodeError, KeyError) as exc:
        print(f"Error: failed to parse SARIF input: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
