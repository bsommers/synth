#!/usr/bin/env python3
"""Blinded Corpus Exporter for LLM & Agent SAST Benchmarking (Issue #13).

Strips in-source GOLD markers and source annotations, anonymizes paths, and emits
a deterministic translation manifest and blinded gold SARIF to prevent LLM prompt cheating.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.evaluate_scanner import extract_findings_from_sarif, normalize_uri  # noqa: E402

MARKER_LINE_RE = re.compile(
    r"^\s*(?://|#|/\*)\s*(?:GOLD|SOURCE|GOLD_SOURCE):\s*CWE-\d{3,5}.*?(?:\*/)?$"
)


def strip_markers_from_source(source_text: str) -> str:
    """Replaces marker comment lines with blank lines to preserve exact code line numbers."""
    lines = source_text.splitlines(keepends=True)
    out_lines = []
    for line in lines:
        if MARKER_LINE_RE.match(line):
            newline = "\r\n" if line.endswith("\r\n") else "\n"
            out_lines.append(newline)
        else:
            out_lines.append(line)
    return "".join(out_lines)


def export_blinded_corpus(
    corpus_root: str,
    output_dir: str,
    languages: Optional[List[str]] = None,
    mode: str = "anonymize",
    seed: int = 42,
    metadata_dir: Optional[str] = None,
) -> Dict[str, Any]:
    """Exports a blinded corpus workspace without markers or disclosing filenames."""
    corpus_path = Path(corpus_root).resolve()
    out_path = Path(output_dir).resolve()
    out_path.mkdir(parents=True, exist_ok=True)
    meta_path = Path(metadata_dir).resolve() if metadata_dir else out_path
    meta_path.mkdir(parents=True, exist_ok=True)


    if languages:
        lang_dirs = [corpus_path / l for l in languages if (corpus_path / l).is_dir()]
    else:
        lang_dirs = [d for d in sorted(corpus_path.iterdir()) if d.is_dir() and not d.name.startswith(".")]

    manifest_entries: List[Dict[str, Any]] = []
    blinded_gold_results: List[Dict[str, Any]] = []

    for lang_dir in sorted(lang_dirs):
        lang_name = lang_dir.name
        gold_sarif_file = lang_dir / "gold.sarif.json"
        gold_findings = []
        if gold_sarif_file.is_file():
            gold_findings = extract_findings_from_sarif(str(gold_sarif_file))

        for file_path in sorted(lang_dir.rglob("*")):
            if not file_path.is_file():
                continue
            if file_path.name.endswith(".json") or file_path.name.endswith(".md"):
                continue

            rel_to_corpus = file_path.relative_to(corpus_path).as_posix()
            norm_rel_uri = normalize_uri(rel_to_corpus)
            content = file_path.read_text(encoding="utf-8", errors="replace")
            stripped_content = strip_markers_from_source(content)

            if mode == "strip_only":
                target_file = out_path / rel_to_corpus
            else:
                ext = file_path.suffix
                parent_name = file_path.parent.name
                if parent_name.startswith("vuln_crossfile_") or parent_name.startswith("negative_crossfile_"):
                    group_hash = hashlib.sha256(f"{lang_name}/{parent_name}_{seed}".encode()).hexdigest()[:8]
                    target_file = out_path / lang_name / f"group_{group_hash}" / file_path.name
                else:
                    file_hash = hashlib.sha256(f"{rel_to_corpus}_{seed}".encode()).hexdigest()[:10]
                    target_file = out_path / lang_name / f"sample_{file_hash}{ext}"

            target_file.parent.mkdir(parents=True, exist_ok=True)
            target_file.write_text(stripped_content, encoding="utf-8")

            blinded_rel_uri = target_file.relative_to(out_path).as_posix()

            matched_gfs = []
            for gf in gold_findings:
                if gf.uri == norm_rel_uri or norm_rel_uri.endswith(gf.uri) or gf.uri.endswith(norm_rel_uri):
                    matched_gfs.append(gf)
                    blinded_gold_results.append({
                        "ruleId": gf.rule_id,
                        "message": {"text": f"Blinded ground truth for {gf.rule_id}"},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": blinded_rel_uri},
                                    "region": {"startLine": gf.start_line},
                                }
                            }
                        ],
                    })

            manifest_entries.append({
                "original_path": rel_to_corpus,
                "blinded_path": blinded_rel_uri,
                "language": lang_name,
                "findings_count": len(matched_gfs),
                "finding_rules": [f.rule_id for f in matched_gfs],
            })

    blinded_sarif = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "synth-blinded-gold",
                        "version": "1.0.0",
                    }
                },
                "results": blinded_gold_results,
            }
        ],
    }

    sarif_out_path = meta_path / "gold.blinded.sarif.json"
    sarif_out_path.write_text(json.dumps(blinded_sarif, indent=2), encoding="utf-8")

    manifest_data = {
        "manifest_version": "1.0.0",
        "export_mode": mode,
        "seed": seed,
        "total_files_exported": len(manifest_entries),
        "total_gold_findings": len(blinded_gold_results),
        "blinded_sarif": "gold.blinded.sarif.json",
        "entries": manifest_entries,
    }

    manifest_out_path = meta_path / "manifest.json"
    manifest_out_path.write_text(json.dumps(manifest_data, indent=2), encoding="utf-8")

    return {
        "output_dir": str(out_path),
        "metadata_dir": str(meta_path),
        "files_exported": len(manifest_entries),
        "gold_findings": len(blinded_gold_results),
        "manifest": str(manifest_out_path),
        "blinded_sarif": str(sarif_out_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Export blinded Synth corpus for LLM evaluation")
    parser.add_argument("--corpus-dir", default=str(Path(__file__).resolve().parent.parent / "corpus"), help="Path to corpus directory")
    parser.add_argument("--output-dir", required=True, help="Destination directory for blinded workspace")
    parser.add_argument("--metadata-dir", default=None, help="Destination directory for metadata and gold SARIF (default: same as output-dir)")
    parser.add_argument("--language", nargs="+", default=None, help="Optional language filter (e.g. python go java)")
    parser.add_argument("--mode", choices=["anonymize", "strip_only"], default="anonymize", help="Export mode (default: anonymize)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for path anonymization (default: 42)")
    args = parser.parse_args()

    try:
        res = export_blinded_corpus(
            corpus_root=args.corpus_dir,
            output_dir=args.output_dir,
            languages=args.language,
            mode=args.mode,
            seed=args.seed,
            metadata_dir=args.metadata_dir,
        )
        print(json.dumps(res, indent=2))
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
