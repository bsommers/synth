"""Derives corpus/<language>/gold.sarif.json from in-source GOLD markers. See
contracts/marker-format.md and contracts/cli-generate.md."""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Optional, Set

# In-source markers can appear in line comments (#, //, /*) or JSON string property values (e.g. "_gold_comment": "GOLD: CWE-NNN").
MARKER_RE = re.compile(r'(?:GOLD:\s*|"[^"]*GOLD:\s*)(CWE-\d{3})\b')
SOURCE_MARKER_RE = re.compile(r'(?:SOURCE:\s*|"[^"]*SOURCE:\s*)(CWE-\d{3})\b')
VULN_FILE_RE = re.compile(r"^vuln_variant_(\d+)\.\w+$")
NEG_FILE_RE = re.compile(r"^negative_(\d+)\.\w+$")
CLASS_DIR_RE = re.compile(r"^cwe-(\d{3})-")

# Depth samples (specs/005-interprocedural-depth). These are a SEPARATE category from vulnerable
# variants: they produce findings, but are never counted against a class's variant requirement, which
# is why feature 005 needed no change to that check (005/research.md §3). `negative_(\d+)` cannot
# match `negative_interproc_1.py` — the `\d+` requires digits immediately after the underscore — so
# the existing collectors are unaffected by these names.
INTERPROC_FILE_RE = re.compile(r"^vuln_interproc_(\d+)\.\w+$")
NEG_INTERPROC_FILE_RE = re.compile(r"^negative_interproc_(\d+)\.\w+$")
CROSSFILE_DIR_RE = re.compile(r"^vuln_crossfile_(\d+)$")
NEG_CROSSFILE_DIR_RE = re.compile(r"^negative_crossfile_(\d+)$")
# Phase 10 paired matrix. Separate from vuln_variant_* so the variant-count rule is unchanged.
# A class that has any matrix file must have vuln_01..08 and safe_01..08, each vuln carrying
# one SOURCE and one GOLD marker (same contract as an inter-procedural sample).
MATRIX_VULN_RE = re.compile(r"^vuln_(0[1-8])_[a-z0-9_]+\.\w+$")
MATRIX_SAFE_RE = re.compile(r"^safe_(0[1-8])_[a-z0-9_]+\.\w+$")
MATRIX_INDEXES = set(range(1, 9))

SARIF_SCHEMA_URL = (
    "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json"
)

REPO_ROOT = Path(__file__).resolve().parent.parent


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


def _collect_indexed_dirs(class_dir: Path, pattern: re.Pattern):
    """Depth-sample groups: a subdirectory holding one logical cross-file sample."""
    dirs = {}
    for d in sorted(class_dir.iterdir()):
        if not d.is_dir():
            continue
        m = pattern.match(d.name)
        if m:
            dirs[int(m.group(1))] = d
    return dirs


def _group_files(group: Path):
    """Sample source files in a cross-file group.

    Skips hidden files and build artifacts (`__pycache__`, `.DS_Store`, editor swap files). Without
    this, a stray `.pyc` left in a class directory makes generation die with a UnicodeDecodeError
    rather than a useful message — a real failure hit during development. `.gitignore` keeps these
    out of the repository, but generation runs against the working tree, not the index."""
    return sorted(
        p
        for p in group.rglob("*")
        if p.is_file()
        and not any(part.startswith(".") or part == "__pycache__" for part in p.relative_to(group).parts)
    )


def _markers_in(path: Path):
    """All GOLD markers in one file, as (line_no, cwe_id) pairs."""
    markers = []
    for line_no, line in enumerate(path.read_text().splitlines(), start=1):
        for cwe in MARKER_RE.findall(line):
            markers.append((line_no, cwe))
    return markers


def _source_markers_in(path: Path):
    """All SOURCE markers in one file, as (line_no, cwe_id) pairs."""
    markers = []
    for line_no, line in enumerate(path.read_text().splitlines(), start=1):
        for cwe in SOURCE_MARKER_RE.findall(line):
            markers.append((line_no, cwe))
    return markers


def _finding_from_vulnerable_file(f: Path, expected_cwe: str):
    """Validates a single-file vulnerable sample and returns its (cwe, uri, line, flow) finding."""
    if _source_markers_in(f):
        raise GeneratorError(f"{f}: single-function sample MUST NOT contain a SOURCE marker")
    markers = _markers_in(f)
    if len(markers) != 1:
        raise GeneratorError(f"{f}: expected exactly 1 GOLD marker, found {len(markers)}")
    marker_line, marker_cwe = markers[0]
    if marker_cwe != expected_cwe:
        raise GeneratorError(
            f"{f}: marker {marker_cwe} does not match directory class {expected_cwe}"
        )
    return (expected_cwe, _uri_for(f), marker_line + 1, None)


def _finding_from_interproc_file(f: Path, expected_cwe: str):
    """Validates an inter-procedural depth sample and returns its finding with Gold Flow."""
    gold_markers = _markers_in(f)
    if len(gold_markers) != 1:
        raise GeneratorError(f"{f}: expected exactly 1 GOLD marker, found {len(gold_markers)}")
    sink_marker_line, sink_cwe = gold_markers[0]
    if sink_cwe != expected_cwe:
        raise GeneratorError(
            f"{f}: marker {sink_cwe} does not match directory class {expected_cwe}"
        )

    source_markers = _source_markers_in(f)
    if len(source_markers) != 1:
        raise GeneratorError(f"{f}: expected exactly 1 SOURCE marker, found {len(source_markers)}")
    source_marker_line, source_cwe = source_markers[0]
    if source_cwe != expected_cwe:
        raise GeneratorError(
            f"{f}: marker {source_cwe} does not match directory class {expected_cwe}"
        )

    uri = _uri_for(f)
    return (expected_cwe, uri, sink_marker_line + 1, (uri, source_marker_line + 1))


def _finding_from_crossfile_group(group: Path, expected_cwe: str):
    """A cross-file group is ONE logical sample: exactly one GOLD marker and one SOURCE marker
    across all its files combined, yielding one finding at the sink with a Gold Flow."""
    files = _group_files(group)
    if len(files) < 2:
        raise GeneratorError(
            f"{group}: a cross-file sample requires at least 2 files, found {len(files)}"
        )

    gold_located = [(f, line_no, cwe) for f in files for line_no, cwe in _markers_in(f)]
    if len(gold_located) != 1:
        raise GeneratorError(
            f"{group}: expected exactly 1 GOLD marker across the group, found {len(gold_located)}"
        )
    sink_file, sink_marker_line, sink_cwe = gold_located[0]
    if sink_cwe != expected_cwe:
        raise GeneratorError(
            f"{sink_file}: marker {sink_cwe} does not match directory class {expected_cwe}"
        )

    source_located = [(f, line_no, cwe) for f in files for line_no, cwe in _source_markers_in(f)]
    if len(source_located) != 1:
        raise GeneratorError(
            f"{group}: expected exactly 1 SOURCE marker across the group, found {len(source_located)}"
        )
    source_file, source_marker_line, source_cwe = source_located[0]
    if source_cwe != expected_cwe:
        raise GeneratorError(
            f"{source_file}: marker {source_cwe} does not match directory class {expected_cwe}"
        )

    return (
        expected_cwe,
        _uri_for(sink_file),
        sink_marker_line + 1,
        (_uri_for(source_file), source_marker_line + 1),
    )


def _reject_markers_in_file(f: Path):
    text = f.read_text()
    if MARKER_RE.findall(text):
        raise GeneratorError(f"{f}: negative sample MUST NOT contain a GOLD marker")
    if SOURCE_MARKER_RE.findall(text):
        raise GeneratorError(f"{f}: negative sample MUST NOT contain a SOURCE marker")


def _reject_markers_in_group(group: Path):
    for f in _group_files(group):
        _reject_markers_in_file(f)


def _uri_for(path: Path) -> str:
    for base in (REPO_ROOT, Path.cwd()):
        try:
            return str(path.relative_to(base)).replace("\\", "/")
        except ValueError:
            pass
        try:
            return str(path.resolve().relative_to(base)).replace("\\", "/")
        except ValueError:
            pass
    return str(path).replace("\\", "/")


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
            if "codeFlows" in result:
                if not isinstance(result["codeFlows"], list):
                    raise GeneratorError("SARIF result codeFlows must be a list")
                for cf in result["codeFlows"]:
                    tfs = cf.get("threadFlows") or []
                    if not tfs:
                        raise GeneratorError("SARIF codeFlow missing threadFlows")
                    for tf in tfs:
                        tflocs = tf.get("locations") or []
                        if not tflocs:
                            raise GeneratorError("SARIF threadFlow missing locations")
                        for tfloc in tflocs:
                            tf_phys = tfloc.get("location", {}).get("physicalLocation", {})
                            if not tf_phys.get("artifactLocation", {}).get("uri"):
                                raise GeneratorError("SARIF threadFlowLocation missing artifactLocation.uri")
                            if not isinstance(tf_phys.get("region", {}).get("startLine"), int):
                                raise GeneratorError("SARIF threadFlowLocation missing integer region.startLine")


# Suites whose class directories hold one vulnerable variant per language rather than the default 2 (or 3).
SUITE_VARIANT_COUNTS = {"sanitizer-bypass": 4}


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
        required_count = SUITE_VARIANT_COUNTS.get(root.name, 3 if expected_cwe in needs_3rd_variant else 2)

        vuln_files = _collect_indexed_files(class_dir, VULN_FILE_RE)
        neg_files = _collect_indexed_files(class_dir, NEG_FILE_RE)

        # Depth samples: collected separately and deliberately NOT added to `vuln_files`, so the
        # variant requirement below counts only single-function variants (005/research.md §3).
        interproc_files = _collect_indexed_files(class_dir, INTERPROC_FILE_RE)
        neg_interproc_files = _collect_indexed_files(class_dir, NEG_INTERPROC_FILE_RE)
        crossfile_groups = _collect_indexed_dirs(class_dir, CROSSFILE_DIR_RE)
        neg_crossfile_groups = _collect_indexed_dirs(class_dir, NEG_CROSSFILE_DIR_RE)

        _check_contiguous(list(vuln_files.keys()), "vulnerable", class_dir)
        _check_contiguous(list(neg_files.keys()), "negative", class_dir)
        _check_contiguous(list(interproc_files.keys()), "inter-procedural", class_dir)
        _check_contiguous(list(neg_interproc_files.keys()), "inter-procedural negative", class_dir)
        _check_contiguous(list(crossfile_groups.keys()), "cross-file", class_dir)
        _check_contiguous(list(neg_crossfile_groups.keys()), "cross-file negative", class_dir)

        if len(vuln_files) != required_count:
            raise GeneratorError(
                f"{class_dir}: expected {required_count} vulnerable variant(s), "
                f"found {len(vuln_files)}"
            )
        if not neg_files:
            raise GeneratorError(f"{class_dir}: at least 1 negative sample is required")

        for idx in sorted(vuln_files):
            findings.append(_finding_from_vulnerable_file(vuln_files[idx], expected_cwe))

        for idx in sorted(interproc_files):
            findings.append(_finding_from_interproc_file(interproc_files[idx], expected_cwe))

        for idx in sorted(crossfile_groups):
            findings.append(_finding_from_crossfile_group(crossfile_groups[idx], expected_cwe))

        for idx in sorted(neg_files):
            _reject_markers_in_file(neg_files[idx])

        for idx in sorted(neg_interproc_files):
            _reject_markers_in_file(neg_interproc_files[idx])

        for idx in sorted(neg_crossfile_groups):
            _reject_markers_in_group(neg_crossfile_groups[idx])

        matrix_vuln = _collect_indexed_files(class_dir, MATRIX_VULN_RE)
        matrix_safe = _collect_indexed_files(class_dir, MATRIX_SAFE_RE)
        if matrix_vuln or matrix_safe:
            if set(matrix_vuln) != MATRIX_INDEXES or set(matrix_safe) != MATRIX_INDEXES:
                raise GeneratorError(
                    f"{class_dir}: phase-10 matrix must be vuln_01..08 and safe_01..08, "
                    f"found vuln={sorted(matrix_vuln)} safe={sorted(matrix_safe)}"
                )
            for idx in sorted(matrix_vuln):
                findings.append(_finding_from_interproc_file(matrix_vuln[idx], expected_cwe))
            for idx in sorted(matrix_safe):
                _reject_markers_in_file(matrix_safe[idx])

    findings.sort(key=lambda t: (t[1], t[2], t[0]))

    sarif_results = []
    for rule_id, uri, start_line, flow in findings:
        entry = {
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
        if flow is not None:
            source_uri, source_line = flow
            entry["codeFlows"] = [
                {
                    "threadFlows": [
                        {
                            "locations": [
                                {
                                    "location": {
                                        "physicalLocation": {
                                            "artifactLocation": {"uri": source_uri},
                                            "region": {"startLine": source_line},
                                        }
                                    }
                                },
                                {
                                    "location": {
                                        "physicalLocation": {
                                            "artifactLocation": {"uri": uri},
                                            "region": {"startLine": start_line},
                                        }
                                    }
                                },
                            ]
                        }
                    ]
                }
            ]
        sarif_results.append(entry)

    sarif_doc = {
        "$schema": SARIF_SCHEMA_URL,
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "synth-gold-generator", "version": "0.1.0"}},
                "results": sarif_results,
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


def _load_needs_3rd_variant(taxonomy_path: Path, language: Optional[str] = None) -> Set[str]:
    """Reads the `needs_3rd_variant` column from corpus/TAXONOMY.md's table by header name, not
    a hardcoded position — the table has gained columns (Rust, requires_unsafe_boundary_negative)
    since this was first written, and a fixed index would silently read the wrong column instead
    of failing loudly (specs/002-rust-corpus/tasks.md T004)."""
    needs: Set[str] = set()
    if language in (
        "prompt-injection",
        "adversarial",
        "crypto-jwt-ssrf",
        "stored-injection",
        "iac-supply-chain",
        "x86_64-asm",
        "arm64-asm",
        "wasm",
        "polyglot-microservices",
        "concurrency-toctou",
        "sanitizer-bypass",
        "xxe-deserialization",
    ):
        return needs
    if not taxonomy_path.exists():
        return needs
    text = taxonomy_path.read_text()

    if language == "solidity":
        lines = []
        in_solidity = False
        for line in text.splitlines():
            if "Solidity" in line and line.startswith("#"):
                in_solidity = True
                continue
            if in_solidity and line.startswith("#") and "Solidity" not in line:
                break
            if in_solidity:
                lines.append(line)
    else:
        lines = []
        for line in text.splitlines():
            if "Solidity" in line and line.startswith("#"):
                break
            lines.append(line)

    variant_col: Optional[int] = None
    for line in lines:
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


def discover_languages(corpus_dir: Optional[Path] = None) -> list:
    if corpus_dir is None:
        corpus_dir = REPO_ROOT / "corpus"
    if not corpus_dir.is_dir():
        return []
    return sorted(
        d.name
        for d in corpus_dir.iterdir()
        if d.is_dir() and not d.name.startswith(".") and d.name != "sanitizers"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate gold-standard SARIF from in-source GOLD markers"
    )
    languages = discover_languages()
    parser.add_argument(
        "--language",
        required=True,
        choices=languages if languages else None,
    )
    return parser


def main(argv: Optional[list] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    root_dir = str(REPO_ROOT / "corpus" / args.language)
    needs_3rd_variant = _load_needs_3rd_variant(REPO_ROOT / "corpus" / "TAXONOMY.md", language=args.language)

    try:
        result = generate_gold(root_dir, needs_3rd_variant=needs_3rd_variant)
    except GeneratorError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({"language": args.language, **result}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
