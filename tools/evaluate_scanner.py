"""Gold-vs-scanner SARIF comparator CLI. See contracts/cli-evaluate.md."""
import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List


import urllib.parse


def normalize_uri(uri: str) -> str:
    """Normalizes artifactLocation URI for robust comparison across scanner output formats."""
    if not uri:
        return ""
    # Strip file:// URI scheme
    if uri.startswith("file://"):
        uri = uri[7:]
        if len(uri) >= 3 and uri[0] == "/" and uri[2] == ":":
            uri = uri[1:]
    # Unquote URL/percent-encoded paths
    uri = urllib.parse.unquote(uri)
    # Normalize Windows backslashes
    uri = uri.replace("\\", "/")
    # If path contains 'corpus/', anchor to 'corpus/...'
    idx = uri.find("corpus/")
    if idx != -1:
        uri = uri[idx:]
    else:
        # Strip leading ./ or /
        while uri.startswith("./"):
            uri = uri[2:]
        uri = uri.lstrip("/")
    return uri


def uris_match(gold_uri: str, scan_uri: str) -> bool:
    """Checks whether normalized gold and scanner URIs reference the same file."""
    if gold_uri == scan_uri:
        return True
    if gold_uri.endswith("/" + scan_uri) or scan_uri.endswith("/" + gold_uri):
        return True
    return False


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
                raw_uri = phys_loc.get("artifactLocation", {}).get("uri", "")
                region = phys_loc.get("region", {})
                start_line = region.get("startLine", 0)
                if raw_uri:
                    norm_uri = normalize_uri(raw_uri)
                    findings.append(VulnerabilityLocation(rule_id, norm_uri, start_line))

    findings.sort(key=lambda f: (f.uri, f.start_line, f.rule_id))
    return findings


def evaluate_scanner(gold_path: str, scanner_path: str, tolerance: int = 3) -> dict:
    """Compares scanner SARIF against the gold standard.

    A match requires identical rule IDs, compatible URIs, and proximity within the line
    tolerance. Minimum-distance one-to-one matching is used to resolve multi-finding ambiguities.
    """
    gold_findings = extract_findings_from_sarif(gold_path)
    scanner_findings = extract_findings_from_sarif(scanner_path)

    # Candidate matches: (distance, gold_line, scan_line, scan_idx, gold_idx)
    candidates = []
    for s_idx, s in enumerate(scanner_findings):
        for g_idx, g in enumerate(gold_findings):
            if s.rule_id == g.rule_id and uris_match(g.uri, s.uri):
                dist = abs(s.start_line - g.start_line)
                if dist <= tolerance:
                    candidates.append((dist, g.start_line, s.start_line, s_idx, g_idx))

    # Sort candidates by distance (ascending), then gold line, then scan line
    candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4]))

    matched_scan = set()
    matched_gold = set()
    for dist, g_line, s_line, s_idx, g_idx in candidates:
        if s_idx not in matched_scan and g_idx not in matched_gold:
            matched_scan.add(s_idx)
            matched_gold.add(g_idx)
            gold_findings[g_idx].matched = True
            scanner_findings[s_idx].matched = True

    tp = len(matched_scan)
    fp = len(scanner_findings) - tp
    fn = len(gold_findings) - len(matched_gold)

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
