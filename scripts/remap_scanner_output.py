#!/usr/bin/env python3
"""Rewrite a scanner's native rule IDs to the corpus's CWE-NNN convention.

    python scripts/remap_scanner_output.py --scanner flawfinder --language c \
        --input raw.sarif.json --output remapped.sarif.json

Why this is a script and not a tool
-----------------------------------
`tools/evaluate_scanner.py` deliberately does NOT do this remapping. Constitution Principle V
requires taxonomy normalization to be an explicit, configurable mapping — never a hardcoded
substitution inside the matching loop. Keeping it out here honors that: the mapping is visible,
per-scanner, and editable, and the harness scores whatever it is handed.

`docs/SCANNER_COMPARISON.md` originally said no remapping script would ship at all, on the grounds
that the mapping depends on how each specific scanner exposes CWE metadata. That reasoning was right
about the *dependency* and wrong about the *conclusion*: four scanners have now been measured, each
needing its own rule, and leaving those rules unwritten meant re-deriving them from scratch every
time. They live here — explicitly per-scanner, and honest about covering only these four.

How each scanner exposes CWE metadata
-------------------------------------
    semgrep     rule.properties.tags contains e.g. "CWE-078: OS Command Injection"
    gosec       rule.relationships[].target.id is a bare CWE number, e.g. "78"
    flawfinder  rule.relationships[].target.id is prefixed, e.g. "CWE-119"; a rule may map to
                several CWEs, so every in-corpus match is emitted
    bandit      native JSON (not SARIF); each result carries issue_cwe.id as an integer

Results whose rule maps to no CWE the target corpus contains are dropped, and the count is
reported — a scanner is not penalized for finding a class this corpus does not cover.
"""
import argparse
import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SARIF_SCHEMA = (
    "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json"
)
SCANNERS = ("semgrep", "gosec", "flawfinder", "bandit", "codeql")


def corpus_cwes(language: str) -> set:
    """The CWE classes this language's corpus actually contains."""
    root = REPO_ROOT / "corpus" / language
    if not root.is_dir():
        sys.exit(f"Error: no corpus for language '{language}'")
    return {f"CWE-{d.name.split('-')[1]}" for d in root.glob("cwe-*") if d.is_dir()}


def _normalize(raw) -> str:
    """'78' | 'CWE-78' | 'CWE-078' -> 'CWE-078' (the corpus pads to three digits)."""
    m = re.search(r"(\d+)", str(raw))
    return f"CWE-{int(m.group(1)):03d}" if m else ""


def _rule_cwes_from_sarif(run: dict, scanner: str) -> dict:
    """rule id -> set of CWEs, read from the scanner's own metadata."""
    mapping = {}
    for rule in run.get("tool", {}).get("driver", {}).get("rules", []):
        cwes = set()
        if scanner in ("semgrep", "codeql"):
            for tag in rule.get("properties", {}).get("tags", []):
                for m in re.finditer(r"\bcwe-(\d+)\b", str(tag), re.IGNORECASE):
                    cwes.add(f"CWE-{int(m.group(1)):03d}")
        else:  # gosec, flawfinder: SARIF taxonomy relationships
            for rel in rule.get("relationships", []):
                if (cwe := _normalize(rel.get("target", {}).get("id", ""))):
                    cwes.add(cwe)
        if cwes:
            mapping[rule["id"]] = cwes
    return mapping


def _result(cwe: str, uri: str, line: int, code_flows: list = None) -> dict:
    res = {
        "ruleId": cwe,
        "message": {"text": f"{cwe} (remapped from the scanner's native rule id)"},
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": {"uri": uri},
                    "region": {"startLine": line},
                }
            }
        ],
    }
    if code_flows:
        res["codeFlows"] = code_flows
    return res


def remap(scanner: str, language: str, raw: dict, path_map: dict) -> tuple:
    valid = corpus_cwes(language)
    out, no_cwe, no_path = [], 0, 0

    if scanner == "bandit":  # native JSON, not SARIF
        for r in raw.get("results", []):
            cwe = _normalize((r.get("issue_cwe") or {}).get("id", ""))
            if not cwe or cwe not in valid:
                no_cwe += 1
                continue
            out.append(_result(cwe, r["filename"], r["line_number"]))
        return out, no_cwe, no_path

    run = raw["runs"][0]
    rule_cwes = _rule_cwes_from_sarif(run, scanner)
    for r in run.get("results", []):
        cwes = rule_cwes.get(r.get("ruleId"), set()) & valid
        if not cwes:
            no_cwe += 1
            continue
        loc = r["locations"][0]["physicalLocation"]
        uri = loc["artifactLocation"]["uri"]
        if scanner == "codeql":
            if not uri.startswith(f"corpus/{language}/"):
                uri = f"corpus/{language}/{uri.lstrip('/')}"
        if path_map:
            key = uri.replace("gostage/", "").lstrip("./")
            if key not in path_map:
                no_path += 1
                continue
            uri = path_map[key]

        code_flows = None
        if "codeFlows" in r:
            import copy
            code_flows = copy.deepcopy(r["codeFlows"])
            if scanner == "codeql":
                for cf in code_flows:
                    for tf in cf.get("threadFlows", []):
                        for loc_item in tf.get("locations", []):
                            aloc = loc_item.get("location", {}).get("physicalLocation", {}).get("artifactLocation", {})
                            if aloc and "uri" in aloc and not aloc["uri"].startswith(f"corpus/{language}/"):
                                aloc["uri"] = f"corpus/{language}/{aloc['uri'].lstrip('/')}"

        # A rule may cite several CWEs (flawfinder does); credit every in-corpus match.
        for cwe in sorted(cwes):
            out.append(_result(cwe, uri, loc["region"]["startLine"], code_flows))
    return out, no_cwe, no_path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--scanner", required=True, choices=SCANNERS)
    ap.add_argument("--language", required=True)
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument(
        "--path-map",
        help="JSON {staged path: corpus path}, for scanners run over a staged tree (see "
        "run_scanners.sh's Go staging)",
    )
    args = ap.parse_args()

    try:
        raw = json.loads(pathlib.Path(args.input).read_text())
        path_map = json.loads(pathlib.Path(args.path_map).read_text()) if args.path_map else {}
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    results, no_cwe, no_path = remap(args.scanner, args.language, raw, path_map)
    pathlib.Path(args.output).write_text(
        json.dumps(
            {
                "$schema": SARIF_SCHEMA,
                "version": "2.1.0",
                "runs": [
                    {
                        "tool": {"driver": {"name": args.scanner, "version": "remapped"}},
                        "results": results,
                    }
                ],
            },
            indent=2,
        )
        + "\n"
    )
    print(
        json.dumps(
            {
                "scanner": args.scanner,
                "language": args.language,
                "remapped": len(results),
                "dropped_no_in_corpus_cwe": no_cwe,
                "dropped_unmapped_path": no_path,
                "output": args.output,
            }
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
