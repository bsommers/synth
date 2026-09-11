"""Score SARIF codeFlows partial credit and MITRE ATT&CK/ATLAS technique rollups.

See specs/007-codeflows-partial-credit/contracts/cli-score-codeflows.md.
"""
import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any, Dict, List, Optional, Tuple

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.evaluate_scanner import normalize_uri, uris_match  # noqa: E402
from tools.recall_by_shape import shape_of_uri  # noqa: E402

try:
    from tools.technique_mapping import load_technique_mapping  # noqa: E402
except ImportError:
    load_technique_mapping = None


@dataclass
class GoldFinding:
    rule_id: str
    uri: str
    start_line: int
    source_uri: Optional[str] = None
    source_line: Optional[int] = None
    shape: str = "single_function"
    matched: bool = False


@dataclass
class ScannerFinding:
    rule_id: str
    uri: str
    start_line: int
    has_code_flows: bool = False
    thread_flows: List[List[Tuple[str, int]]] = field(default_factory=list)


def _empty_bucket() -> Dict[str, int]:
    return {
        "eligible": 0,
        "flow_matched": 0,
        "flow_wrong_source": 0,
        "no_flow_reported": 0,
    }


def _extract_gold_findings(gold_path: str) -> List[GoldFinding]:
    with open(gold_path, "r", encoding="utf-8") as f:
        sarif_data = json.load(f)

    findings: List[GoldFinding] = []
    for run in sarif_data.get("runs", []):
        for result in run.get("results", []):
            rule_id = result.get("ruleId", "UNKNOWN")
            locs = result.get("locations", [])
            if not locs:
                continue
            phys = locs[0].get("physicalLocation", {})
            raw_uri = phys.get("artifactLocation", {}).get("uri", "")
            start_line = phys.get("region", {}).get("startLine", 0)
            if not raw_uri:
                continue
            uri = normalize_uri(raw_uri)

            source_uri = None
            source_line = None
            code_flows = result.get("codeFlows", [])
            if code_flows:
                tfs = code_flows[0].get("threadFlows", [])
                if tfs:
                    tf_locs = tfs[0].get("locations", [])
                    if len(tf_locs) >= 2:
                        src_phys = tf_locs[0].get("location", {}).get("physicalLocation", {})
                        raw_src_uri = src_phys.get("artifactLocation", {}).get("uri")
                        if raw_src_uri:
                            source_uri = normalize_uri(raw_src_uri)
                        source_line = src_phys.get("region", {}).get("startLine")

            shape = shape_of_uri(uri)
            findings.append(
                GoldFinding(
                    rule_id=rule_id,
                    uri=uri,
                    start_line=start_line,
                    source_uri=source_uri,
                    source_line=source_line,
                    shape=shape,
                )
            )

    findings.sort(key=lambda g: (g.uri, g.start_line, g.rule_id))
    return findings


def _extract_scanner_findings(scanner_path: str) -> List[ScannerFinding]:
    with open(scanner_path, "r", encoding="utf-8") as f:
        sarif_data = json.load(f)

    findings: List[ScannerFinding] = []
    for run in sarif_data.get("runs", []):
        for result in run.get("results", []):
            rule_id = result.get("ruleId", "UNKNOWN")
            has_code_flows = "codeFlows" in result

            thread_flows: List[List[Tuple[str, int]]] = []
            if has_code_flows:
                for cf in result.get("codeFlows", []):
                    for tf in cf.get("threadFlows", []):
                        locs: List[Tuple[str, int]] = []
                        for tfloc in tf.get("locations", []):
                            phys = tfloc.get("location", {}).get("physicalLocation", {})
                            u = phys.get("artifactLocation", {}).get("uri", "")
                            l = phys.get("region", {}).get("startLine", 0)
                            if u:
                                locs.append((normalize_uri(u), l))
                        if locs:
                            thread_flows.append(locs)

            for loc in result.get("locations", []):
                phys = loc.get("physicalLocation", {})
                raw_uri = phys.get("artifactLocation", {}).get("uri", "")
                start_line = phys.get("region", {}).get("startLine", 0)
                if raw_uri:
                    findings.append(
                        ScannerFinding(
                            rule_id=rule_id,
                            uri=normalize_uri(raw_uri),
                            start_line=start_line,
                            has_code_flows=has_code_flows,
                            thread_flows=thread_flows,
                        )
                    )

    findings.sort(key=lambda s: (s.uri, s.start_line, s.rule_id))
    return findings


def score_codeflows(gold_path: str, scanner_path: str, tolerance: int = 1) -> Dict[str, Any]:
    gold_findings = _extract_gold_findings(gold_path)
    scanner_findings = _extract_scanner_findings(scanner_path)

    by_shape = {
        "interprocedural": _empty_bucket(),
        "cross_file": _empty_bucket(),
    }
    by_class: Dict[str, Dict[str, Dict[str, int]]] = {}
    overall = _empty_bucket()

    # Pre-populate by_class for any CWE class that has depth samples in gold
    for g in gold_findings:
        if g.source_uri is not None and g.source_line is not None:
            if g.rule_id not in by_class:
                by_class[g.rule_id] = {
                    "interprocedural": _empty_bucket(),
                    "cross_file": _empty_bucket(),
                }

    # Tracking for per-class TP/FP/FN to support by_technique
    class_tp: Dict[str, int] = {}
    class_fp: Dict[str, int] = {}

    candidates = []
    for s_idx, s in enumerate(scanner_findings):
        for g_idx, g in enumerate(gold_findings):
            if s.rule_id == g.rule_id and uris_match(g.uri, s.uri):
                dist = abs(s.start_line - g.start_line)
                if dist <= tolerance:
                    candidates.append((dist, g.start_line, s.start_line, s_idx, g_idx))

    candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4]))

    matched_scan = set()
    matched_gold = set()
    scan_to_gold: Dict[int, int] = {}
    for dist, g_line, s_line, s_idx, g_idx in candidates:
        if s_idx not in matched_scan and g_idx not in matched_gold:
            matched_scan.add(s_idx)
            matched_gold.add(g_idx)
            gold_findings[g_idx].matched = True
            scan_to_gold[s_idx] = g_idx

    for s_idx, scan_find in enumerate(scanner_findings):
        if s_idx in scan_to_gold:
            g_idx = scan_to_gold[s_idx]
            matched_gold_find = gold_findings[g_idx]
            class_tp[scan_find.rule_id] = class_tp.get(scan_find.rule_id, 0) + 1

            if matched_gold_find.source_uri is None or matched_gold_find.source_line is None:
                continue

            shape = matched_gold_find.shape
            cwe = matched_gold_find.rule_id

            if not scan_find.has_code_flows or not scan_find.thread_flows:
                outcome = "no_flow_reported"
            else:
                matched_source = False
                for tf in scan_find.thread_flows:
                    first_uri, first_line = tf[0]
                    if (
                        uris_match(matched_gold_find.source_uri, first_uri)
                        and abs(first_line - matched_gold_find.source_line) <= tolerance
                    ):
                        matched_source = True
                        break
                if matched_source:
                    outcome = "flow_matched"
                else:
                    outcome = "flow_wrong_source"

            overall["eligible"] += 1
            overall[outcome] += 1

            if shape in by_shape:
                by_shape[shape]["eligible"] += 1
                by_shape[shape][outcome] += 1

            if cwe not in by_class:
                by_class[cwe] = {
                    "interprocedural": _empty_bucket(),
                    "cross_file": _empty_bucket(),
                }
            if shape in by_class[cwe]:
                by_class[cwe][shape]["eligible"] += 1
                by_class[cwe][shape][outcome] += 1
        else:
            class_fp[scan_find.rule_id] = class_fp.get(scan_find.rule_id, 0) + 1

    # Per-class False Negatives
    class_fn: Dict[str, int] = {}
    for g in gold_findings:
        if not g.matched:
            class_fn[g.rule_id] = class_fn.get(g.rule_id, 0) + 1

    # Optional technique rollup (T025 integration)
    by_technique: Dict[str, Dict[str, int]] = {}
    mapping = None
    if load_technique_mapping is not None:
        mapping_path = Path(__file__).resolve().parent.parent / "corpus" / "TECHNIQUE_MAPPING.md"
        if mapping_path.exists():
            try:
                mapping = load_technique_mapping(str(mapping_path))
            except Exception:
                mapping = None

    if mapping:
        # Collect all CWEs seen in gold or scanner
        all_cwes = sorted(set(list(class_tp) + list(class_fp) + list(class_fn)))
        for cwe in all_cwes:
            tp = class_tp.get(cwe, 0)
            fp = class_fp.get(cwe, 0)
            fn = class_fn.get(cwe, 0)
            if cwe in mapping:
                tech_ids = mapping[cwe].get("attck", []) + mapping[cwe].get("atlas", [])
                for tid in tech_ids:
                    if tid not in by_technique:
                        by_technique[tid] = {"True_Positives": 0, "False_Positives": 0, "False_Negatives": 0}
                    by_technique[tid]["True_Positives"] += tp
                    by_technique[tid]["False_Positives"] += fp
                    by_technique[tid]["False_Negatives"] += fn

    # Sort by_class keys for deterministic output (Principle II)
    sorted_by_class = {k: by_class[k] for k in sorted(by_class)}
    sorted_by_technique = {k: by_technique[k] for k in sorted(by_technique)}

    return {
        "flow_fidelity": {
            "by_shape": by_shape,
            "by_class": sorted_by_class,
            "overall": overall,
        },
        "by_technique": sorted_by_technique,
        "config": {
            "Line_Tolerance": tolerance,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score SARIF codeFlows partial credit & technique aggregation"
    )
    parser.add_argument("--gold", required=True, help="Path to gold.sarif.json")
    parser.add_argument("--scanner", required=True, help="Path to scanner SARIF output")
    parser.add_argument("--tolerance", type=int, default=1, help="Line number tolerance window (default: 1)")
    args = parser.parse_args()

    gold_path = Path(args.gold)
    scanner_path = Path(args.scanner)

    if not gold_path.is_file() or not scanner_path.is_file():
        print("Error: --gold or --scanner file does not exist", file=sys.stderr)
        return 1

    try:
        result = score_codeflows(str(gold_path), str(scanner_path), tolerance=args.tolerance)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
