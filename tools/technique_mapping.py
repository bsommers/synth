"""Loads and validates CWE to MITRE ATT&CK / ATLAS technique mappings.

See specs/007-codeflows-partial-credit/contracts/cli-technique-mapping.md.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set

ATTCK_ID_RE = re.compile(r"^T\d{4}(?:\.\d{3})?$")
ATLAS_ID_RE = re.compile(r"^AML\.T\d{4}(?:\.\d{3})?$")
CWE_RE = re.compile(r"^CWE-\d{3}\b")

# Secondary & subsumed rule aliases for cross-CWE matching
RULE_ALIASES: Dict[str, Set[str]] = {
    "CWE-077": {"CWE-078"},
    "CWE-078": {"CWE-077"},
    "CWE-119": {"CWE-125", "CWE-787"},
    "CWE-125": {"CWE-119"},
    "CWE-787": {"CWE-119"},
    "CWE-434": {"CWE-022", "CWE-094", "CWE-078"},
    "CWE-789": {"CWE-770", "CWE-400"},
    "CWE-770": {"CWE-789", "CWE-400"},
    "CWE-276": {"CWE-732"},
    "CWE-732": {"CWE-276"},
    "CWE-327": {"CWE-328"},
    "CWE-328": {"CWE-327"},
    "CWE-362": {"CWE-367"},
    "CWE-367": {"CWE-362"},
    "CWE-611": {"CWE-776"},
    "CWE-776": {"CWE-611"},
}


def get_rule_aliases(cwe_id: str) -> Set[str]:
    """Returns valid secondary/alias CWE IDs for a given CWE."""
    return set(RULE_ALIASES.get(cwe_id, set()))


def rules_match(gold_rule: str, scan_rule: str, allow_aliases: bool = False) -> bool:
    """Checks whether scanner rule matches gold rule, optionally permitting known CWE aliases."""
    if gold_rule == scan_rule:
        return True
    if allow_aliases:
        if scan_rule in RULE_ALIASES.get(gold_rule, set()):
            return True
        if gold_rule in RULE_ALIASES.get(scan_rule, set()):
            return True
    return False


def _parse_id_list(cell: str) -> List[str]:
    """Parses a comma- or whitespace-separated list of technique IDs, stripping dashes/placeholders."""
    raw = cell.strip()
    if not raw or raw in ("—", "-", "none", "N/A"):
        return []
    # Replace commas with spaces and split
    tokens = [t.strip() for t in raw.replace(",", " ").split()]
    return [t for t in tokens if t and t not in ("—", "-")]


def load_technique_mapping(mapping_path: str) -> Dict[str, Dict[str, Any]]:
    """Loads corpus/TECHNIQUE_MAPPING.md and returns a dict mapping CWE ID to its technique IDs."""
    path = Path(mapping_path)
    if not path.is_file():
        raise FileNotFoundError(f"Mapping file not found: {mapping_path}")

    mapping: Dict[str, Dict[str, Any]] = {}
    lines = path.read_text(encoding="utf-8").splitlines()

    headers: List[str] = []
    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if not headers:
            headers = [c.lower() for c in cells]
            continue
        if all(set(c) <= {"-", " "} for c in cells):
            continue  # Separator row

        if not cells or not CWE_RE.match(cells[0]):
            continue

        row_dict = {h: (cells[i] if i < len(cells) else "") for i, h in enumerate(headers)}
        cwe_id = CWE_RE.match(cells[0]).group(0)

        # Find columns
        attck_cell = ""
        atlas_cell = ""
        notes_cell = ""
        for k, v in row_dict.items():
            if "att&ck" in k or "attck" in k:
                attck_cell = v
            elif "atlas" in k:
                atlas_cell = v
            elif "note" in k:
                notes_cell = v

        attck_ids = _parse_id_list(attck_cell)
        atlas_ids = _parse_id_list(atlas_cell)

        mapping[cwe_id] = {
            "attck": attck_ids,
            "atlas": atlas_ids,
            "note": notes_cell,
        }

    return mapping


def _load_taxonomy_cwes(taxonomy_path: str) -> Set[str]:
    path = Path(taxonomy_path)
    if not path.is_file():
        raise FileNotFoundError(f"Taxonomy file not found: {taxonomy_path}")

    cwes = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if cells and CWE_RE.match(cells[0]):
            cwes.add(CWE_RE.match(cells[0]).group(0))
    return cwes


def validate_technique_mapping(taxonomy_path: str, mapping_path: str) -> Dict[str, Any]:
    taxonomy_cwes = _load_taxonomy_cwes(taxonomy_path)
    mapping = load_technique_mapping(mapping_path)

    unmapped = []
    malformed_ids = []

    for cwe in sorted(taxonomy_cwes):
        if cwe not in mapping:
            unmapped.append(cwe)
            continue
        entry = mapping[cwe]
        attck_list = entry.get("attck", [])
        atlas_list = entry.get("atlas", [])
        note = entry.get("note", "").lower()

        if not attck_list and not atlas_list and not re.search(r"\bnone\b", note, re.IGNORECASE):
            unmapped.append(cwe)

        for tid in attck_list:
            if not ATTCK_ID_RE.match(tid):
                malformed_ids.append({"cwe_id": cwe, "framework": "attck", "value": tid})

        for tid in atlas_list:
            if not ATLAS_ID_RE.match(tid):
                malformed_ids.append({"cwe_id": cwe, "framework": "atlas", "value": tid})

    return {
        "classes_checked": len(taxonomy_cwes),
        "unmapped": unmapped,
        "malformed_ids": malformed_ids,
    }


REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate MITRE ATT&CK and ATLAS technique mapping table"
    )
    parser.add_argument(
        "--validate", action="store_true", default=True, help="Validate mapping against taxonomy (default: True)"
    )
    parser.add_argument(
        "--taxonomy", default=str(REPO_ROOT / "corpus" / "TAXONOMY.md"), help="Path to corpus/TAXONOMY.md"
    )
    parser.add_argument(
        "--mapping", default=str(REPO_ROOT / "corpus" / "TECHNIQUE_MAPPING.md"), help="Path to corpus/TECHNIQUE_MAPPING.md"
    )
    args = parser.parse_args()

    try:
        res = validate_technique_mapping(args.taxonomy, args.mapping)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(res, indent=2))
    if res["unmapped"] or res["malformed_ids"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
