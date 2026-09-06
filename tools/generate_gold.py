"""Derives corpus/<language>/gold.sarif.json from in-source GOLD markers. See
contracts/marker-format.md and contracts/cli-generate.md."""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Optional, Set

MARKER_RE = re.compile(r"GOLD: (CWE-\d{3})\b")
VULN_FILE_RE = re.compile(r"^vuln_variant_(\d+)\.\w+$")
NEG_FILE_RE = re.compile(r"^negative_(\d+)\.\w+$")
CLASS_DIR_RE = re.compile(r"^cwe-(\d{3})-")

SARIF_SCHEMA_URL = (
    "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json"
)


class GeneratorError(Exception):
    pass


def _check_contiguous(indices, kind: str, class_dir: Path):
    if indices and sorted(indices) != list(range(1, len(indices) + 1)):
        raise GeneratorError(
            f"{class_dir}: {kind} variant_index values must be contiguous starting at 1, "
            f"got {sorted(indices)}"
        )


def _collect_indexed_files(class_dir: Path, pattern: re.Pattern):
    files = {}
    for f in sorted(class_dir.iterdir()):
        m = pattern.match(f.name)
        if m:
            files[int(m.group(1))] = f
    return files


def _uri_for(path: Path) -> str:
    try:
        return str(path.relative_to(Path.cwd()))
    except ValueError:
        return str(path)


def validate_sarif_structure(doc: dict) -> None:
    """Stdlib-only structural check of required SARIF v2.1.0 fields (research.md #7)."""
    if not doc.get("$schema"):
        raise GeneratorError("SARIF document missing $schema")
    if doc.get("version") != "2.1.0":
        raise GeneratorError("SARIF document version must be '2.1.0'")
    runs = doc.get("runs")
    if not runs:
        raise GeneratorError("SARIF document must have a non-empty 'runs' list")
    for run in runs:
        if not run.get("tool", {}).get("driver", {}).get("name"):
            raise GeneratorError("SARIF run missing tool.driver.name")
        for result in run.get("results", []):
            if not result.get("ruleId"):
                raise GeneratorError("SARIF result missing ruleId")
            if "message" not in result:
                raise GeneratorError("SARIF result missing message")
            locs = result.get("locations") or []
            if not locs:
                raise GeneratorError("SARIF result missing locations")
            phys = locs[0].get("physicalLocation", {})
            if not phys.get("artifactLocation", {}).get("uri"):
                raise GeneratorError("SARIF result location missing artifactLocation.uri")
            if not isinstance(phys.get("region", {}).get("startLine"), int):
                raise GeneratorError("SARIF result location missing integer region.startLine")


def generate_gold(root_dir: str, needs_3rd_variant: Optional[Set[str]] = None) -> dict:
    needs_3rd_variant = needs_3rd_variant or set()
    root = Path(root_dir)
    if not root.exists():
        raise GeneratorError(f"corpus root not found: {root_dir}")

    class_dirs = sorted(
        d for d in root.iterdir() if d.is_dir() and CLASS_DIR_RE.match(d.name)
    )

    findings = []  # (rule_id, uri, start_line)

    for class_dir in class_dirs:
        expected_cwe = f"CWE-{CLASS_DIR_RE.match(class_dir.name).group(1)}"
        required_count = 3 if expected_cwe in needs_3rd_variant else 2

        vuln_files = _collect_indexed_files(class_dir, VULN_FILE_RE)
        neg_files = _collect_indexed_files(class_dir, NEG_FILE_RE)

        _check_contiguous(list(vuln_files.keys()), "vulnerable", class_dir)
        _check_contiguous(list(neg_files.keys()), "negative", class_dir)

        if len(vuln_files) != required_count:
            raise GeneratorError(
                f"{class_dir}: expected {required_count} vulnerable variant(s), "
                f"found {len(vuln_files)}"
            )
        if not neg_files:
            raise GeneratorError(f"{class_dir}: at least 1 negative sample is required")

        for idx in sorted(vuln_files):
            f = vuln_files[idx]
            lines = f.read_text().splitlines()
            markers = []
            for line_no, line in enumerate(lines, start=1):
                for cwe in MARKER_RE.findall(line):
                    markers.append((line_no, cwe))
            if len(markers) != 1:
                raise GeneratorError(
                    f"{f}: expected exactly 1 GOLD marker, found {len(markers)}"
                )
            marker_line, marker_cwe = markers[0]
            if marker_cwe != expected_cwe:
                raise GeneratorError(
                    f"{f}: marker {marker_cwe} does not match directory class {expected_cwe}"
                )
            findings.append((expected_cwe, _uri_for(f), marker_line + 1))

        for idx in sorted(neg_files):
            f = neg_files[idx]
            if MARKER_RE.findall(f.read_text()):
                raise GeneratorError(f"{f}: negative sample MUST NOT contain a GOLD marker")

    findings.sort(key=lambda t: (t[1], t[2], t[0]))

    sarif_doc = {
        "$schema": SARIF_SCHEMA_URL,
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "synth-gold-generator", "version": "0.1.0"}},
                "results": [
                    {
                        "ruleId": rule_id,
                        "message": {"text": f"Gold-standard {rule_id} finding (synthetic corpus)."},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": uri},
                                    "region": {"startLine": start_line},
                                }
                            }
                        ],
                    }
                    for rule_id, uri, start_line in findings
                ],
            }
        ],
    }

    validate_sarif_structure(sarif_doc)

    gold_path = root / "gold.sarif.json"
    gold_path.write_text(json.dumps(sarif_doc, indent=2) + "\n")

    return {
        "gold_path": str(gold_path),
        "classes_found": len(class_dirs),
        "findings_written": len(findings),
    }


def _load_needs_3rd_variant(taxonomy_path: Path) -> Set[str]:
    """Reads the `needs_3rd_variant` column from corpus/TAXONOMY.md's table by header name, not
    a hardcoded position — the table has gained columns (Rust, requires_unsafe_boundary_negative)
    since this was first written, and a fixed index would silently read the wrong column instead
    of failing loudly (specs/002-rust-corpus/tasks.md T004)."""
    needs: Set[str] = set()
    if not taxonomy_path.exists():
        return needs
    variant_col: Optional[int] = None
    for line in taxonomy_path.read_text().splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if variant_col is None:
            if "needs_3rd_variant" in parts:
                variant_col = parts.index("needs_3rd_variant")
            continue
        if set(line.replace("|", "").strip()) <= {"-"}:
            continue  # header separator row (---|---|...)
        if not parts or not parts[0].startswith("CWE-") or len(parts) <= variant_col:
            continue
        cwe_id, flag = parts[0], parts[variant_col].lower()
        if flag == "yes":
            needs.add(cwe_id)
    return needs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate gold-standard SARIF from in-source GOLD markers"
    )
    parser.add_argument(
        "--language", required=True, choices=["java", "go", "python", "rust", "zig", "c"]
    )
    args = parser.parse_args()

    root_dir = f"corpus/{args.language}"
    needs_3rd_variant = _load_needs_3rd_variant(Path("corpus/TAXONOMY.md"))

    try:
        result = generate_gold(root_dir, needs_3rd_variant=needs_3rd_variant)
    except GeneratorError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({"language": args.language, **result}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
