"""Gold-vs-scanner SARIF comparator CLI. See contracts/cli-evaluate.md."""
import argparse
import hashlib
import json
import sys
import urllib.parse
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.stats import mcc, mcc_cluster_bootstrap, with_uncertainty, youden_j  # noqa: E402
from tools.technique_mapping import rules_match  # noqa: E402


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
    idx = uri.rfind("corpus/")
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
        # Build base URI map for this run
        base_ids = run.get("originalUriBaseIds", {})
        for result in run.get("results", []):
            rule_id = result.get("ruleId", "UNKNOWN")
            for loc in result.get("locations", []):
                phys_loc = loc.get("physicalLocation", {})
                artifact = phys_loc.get("artifactLocation", {})
                raw_uri = artifact.get("uri", "")
                uri_base_id = artifact.get("uriBaseId")
                region = phys_loc.get("region", {})
                start_line = region.get("startLine", 0)
                if raw_uri:
                    # Resolve uriBaseId if present
                    if uri_base_id and uri_base_id in base_ids:
                        base_uri = base_ids[uri_base_id].get("uri", "")
                        # Combine base and relative URI
                        raw_uri = base_uri.rstrip("/") + "/" + raw_uri.lstrip("/")
                    norm_uri = normalize_uri(raw_uri)
                    findings.append(VulnerabilityLocation(rule_id, norm_uri, start_line))

    findings.sort(key=lambda f: (f.uri, f.start_line, f.rule_id))
    return findings


def _cluster_key(uri: str) -> str:
    """Weakness-class cluster for a normalized URI: nearest `cwe-*` directory, else the parent."""
    parts = uri.split("/")[:-1]
    for part in reversed(parts):
        if part.startswith("cwe-"):
            return part
    return parts[-1] if parts else ""


def _negative_files(gold_path: str) -> List[str]:
    """Normalized URIs of every negative sample file under the gold file's corpus directory."""
    root = Path(gold_path).resolve().parent
    return sorted(
        normalize_uri(str(p))
        for p in root.rglob("negative*")
        if p.is_file() and p.suffix != ".json"
    )


def evaluate_scanner(
    gold_path: str,
    scanner_path: str,
    tolerance: int = 1,
    include_ci: bool = False,
    ci_level: float = 0.95,
    min_n: int = 0,
    tn: Optional[int] = None,
    allow_aliases: bool = False,
    auto_tn: bool = False,
    bootstrap_iters: int = 2000,
    bootstrap_seed: int = 0,
) -> dict:
    """Compares scanner SARIF against the gold standard.

    A match requires identical rule IDs (or accepted aliases), compatible URIs, and proximity
    within the line tolerance. Minimum-distance one-to-one matching is used to resolve
    multi-finding ambiguities.
    """
    gold_findings = extract_findings_from_sarif(gold_path)
    scanner_findings = extract_findings_from_sarif(scanner_path)

    # Candidate matches: (not_exact, distance, gold_line, scan_line, scan_idx, gold_idx)
    candidates = []
    for s_idx, s in enumerate(scanner_findings):
        for g_idx, g in enumerate(gold_findings):
            if rules_match(g.rule_id, s.rule_id, allow_aliases=allow_aliases) and uris_match(g.uri, s.uri):
                dist = abs(s.start_line - g.start_line)
                if dist <= tolerance:
                    is_exact = (g.rule_id == s.rule_id)
                    candidates.append((not is_exact, dist, g.start_line, s.start_line, s_idx, g_idx))

    # Sort candidates by exact match first, then distance (ascending), gold line, scan line
    candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5]))

    matched_scan = set()
    matched_gold = set()
    exact_matches = 0
    proximate_matches = 0

    for not_exact, dist, g_line, s_line, s_idx, g_idx in candidates:
        if s_idx not in matched_scan and g_idx not in matched_gold:
            matched_scan.add(s_idx)
            matched_gold.add(g_idx)
            gold_findings[g_idx].matched = True
            scanner_findings[s_idx].matched = True
            if dist == 0:
                exact_matches += 1
            else:
                proximate_matches += 1

    tp = len(matched_scan)
    fp = len(scanner_findings) - tp
    fn = len(gold_findings) - len(matched_gold)

    # Classify False Positives (Issue #16)
    decoy_sink_fps = 0
    unrelated_line_fps = 0
    for s_idx, s in enumerate(scanner_findings):
        if s_idx not in matched_scan:
            if "negative" in s.uri or any(uris_match(g.uri, s.uri) and abs(s.start_line - g.start_line) <= 15 for g in gold_findings):
                decoy_sink_fps += 1
            else:
                unrelated_line_fps += 1

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

    # Macro-recall across unique CWE classes in gold (Issue #37)
    gold_by_class = {}
    for g in gold_findings:
        gold_by_class.setdefault(g.rule_id, []).append(g)
    
    class_recalls = []
    for rule_id, g_list in gold_by_class.items():
        matched_in_class = sum(1 for g in g_list if g.matched)
        class_recalls.append(matched_in_class / len(g_list))
    macro_recall = sum(class_recalls) / len(class_recalls) if class_recalls else 0.0

    metrics = {
        "True_Positives": tp,
        "False_Positives": fp,
        "False_Negatives": fn,
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
        "F1_Score": round(f1_score, 4),
        "Macro_Recall": round(macro_recall, 4),
        "Exact_Matches": exact_matches,
        "Proximate_Matches": proximate_matches,
        "Decoy_Sink_FPs": decoy_sink_fps,
        "Unrelated_Line_FPs": unrelated_line_fps,
    }

    clusters = None
    if auto_tn and tn is None:
        # Each negative sample file is one true negative unless the scanner alerted in it.
        negatives = _negative_files(gold_path)
        per_class = {}

        def cell(key):
            return per_class.setdefault(key, [0, 0, 0, 0])  # tp, fp, fn, tn

        for g in gold_findings:
            cell(_cluster_key(g.uri))[0 if g.matched else 2] += 1
        for s in scanner_findings:
            if not s.matched:
                cell(_cluster_key(s.uri))[1] += 1
        for n_uri in negatives:
            if not any(uris_match(n_uri, s.uri) for s in scanner_findings):
                cell(_cluster_key(n_uri))[3] += 1
        tn = sum(c[3] for c in per_class.values())
        clusters = [tuple(c) for _, c in sorted(per_class.items())]

    if tn is not None:
        specificity = tn / (tn + fp) if (tn + fp) > 0 else 0.0
        metrics["True_Negatives"] = tn
        metrics["Specificity"] = round(specificity, 4)
        metrics["MCC"] = round(mcc(tp, fp, fn, tn), 4)
        metrics["Youdens_J"] = round(youden_j(tp, fp, fn, tn), 4)

    output = {
        "metrics": metrics,
        "config": {
            "Line_Tolerance": tolerance,
            "Total_Ground_Truth": len(gold_findings),
            "Total_Scanner_Alerts": len(scanner_findings),
        },
    }

    if include_ci:
        output["confidence_intervals"] = with_uncertainty(
            metrics, level=ci_level, min_n=min_n
        )
        if clusters is not None:
            output["confidence_intervals"]["MCC"] = mcc_cluster_bootstrap(
                clusters, alpha=1.0 - ci_level, iters=bootstrap_iters, seed=bootstrap_seed
            )

    return output


def create_manifest(
    gold_path: str,
    scanner_path: str,
    results: dict,
    tolerance: int,
) -> dict:
    """Generates an execution manifest for reproducibility."""
    def _hash(p: str) -> str:
        try:
            return hashlib.sha256(Path(p).read_bytes()).hexdigest()
        except Exception:
            return ""

    return {
        "manifest_version": "1.0.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "inputs": {
            "gold": {
                "path": str(gold_path),
                "sha256": _hash(gold_path),
            },
            "scanner": {
                "path": str(scanner_path),
                "sha256": _hash(scanner_path),
            },
        },
        "config": {
            "Line_Tolerance": tolerance,
        },
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate Scanner SARIF against Gold Standard")
    parser.add_argument("--gold", required=True, help="Path to gold_standard.sarif")
    parser.add_argument("--scanner", required=True, help="Path to scanner_output.sarif")
    parser.add_argument("--tolerance", type=int, default=1, help="Line number tolerance window (default: 1)")
    parser.add_argument("--ci", action="store_true", help="Include 95%% confidence intervals for precision, recall, and F1")
    parser.add_argument("--ci-level", type=float, default=0.95, help="Confidence interval level (default: 0.95)")
    parser.add_argument("--min-n", type=int, default=0, help="Minimum sample size below which point estimates are withheld")
    parser.add_argument("--tn", type=int, default=None, help="True Negative count (enables Specificity, MCC, and Youden's J)")
    parser.add_argument("--auto-tn", action="store_true", help="Derive True Negatives from the corpus negative samples (negative sample files with no scanner alert); with --ci also reports a per-class cluster-bootstrap MCC interval")
    parser.add_argument("--bootstrap-iters", type=int, default=2000, help="Bootstrap resamples for the MCC interval (default: 2000)")
    parser.add_argument("--bootstrap-seed", type=int, default=0, help="Bootstrap RNG seed (default: 0)")
    parser.add_argument("--allow-aliases", action="store_true", help="Allow secondary/subsumed CWE rule aliases (e.g. CWE-077/078, CWE-119/125/787)")
    parser.add_argument("--manifest", type=str, default=None, help="Optional path to write reproducibility execution manifest JSON")
    args = parser.parse_args()

    if not Path(args.gold).exists() or not Path(args.scanner).exists():
        print("Error: One or both SARIF files do not exist.", file=sys.stderr)
        return 1

    try:
        results = evaluate_scanner(
            args.gold,
            args.scanner,
            tolerance=args.tolerance,
            include_ci=args.ci,
            ci_level=args.ci_level,
            min_n=args.min_n,
            tn=args.tn,
            allow_aliases=args.allow_aliases,
            auto_tn=args.auto_tn,
            bootstrap_iters=args.bootstrap_iters,
            bootstrap_seed=args.bootstrap_seed,
        )
    except (json.JSONDecodeError, KeyError) as exc:
        print(f"Error: failed to parse SARIF input: {exc}", file=sys.stderr)
        return 1

    if args.manifest:
        manifest_data = create_manifest(args.gold, args.scanner, results, args.tolerance)
        Path(args.manifest).write_text(json.dumps(manifest_data, indent=2), encoding="utf-8")

    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
