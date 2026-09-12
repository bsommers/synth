"""Unit tests for tools.export_blinded (Issue #13)."""
import json
from pathlib import Path

import pytest

from tools.export_blinded import export_blinded_corpus, strip_markers_from_source


def test_strip_markers_from_source_preserves_line_count():
    source = (
        "def query_user(user_input):\n"
        "    # GOLD: CWE-089\n"
        "    return db.execute(f'SELECT * FROM users WHERE id = {user_input}')\n"
    )
    stripped = strip_markers_from_source(source)
    assert "# GOLD: CWE-089" not in stripped
    assert "def query_user" in stripped
    assert "return db.execute" in stripped
    # Line count must be exactly identical
    assert len(source.splitlines()) == len(stripped.splitlines())


def test_export_blinded_corpus_creates_workspace_and_manifest(tmp_path):
    corpus_dir = tmp_path / "corpus"
    py_dir = corpus_dir / "python" / "cwe-089-sql-injection"
    py_dir.mkdir(parents=True, exist_ok=True)

    sample_code = (
        "import sqlite3\n"
        "def get_user(val):\n"
        "    # GOLD: CWE-089\n"
        "    return cursor.execute('SELECT * FROM t WHERE id=' + val)\n"
    )
    (py_dir / "vuln_variant_1.py").write_text(sample_code)

    gold_sarif = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "synth-gold-generator", "version": "0.1.0"}},
                "results": [
                    {
                        "ruleId": "CWE-089",
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {
                                        "uri": "python/cwe-089-sql-injection/vuln_variant_1.py"
                                    },
                                    "region": {"startLine": 4},
                                }
                            }
                        ],
                    }
                ],
            }
        ],
    }
    (corpus_dir / "python" / "gold.sarif.json").write_text(json.dumps(gold_sarif, indent=2))

    out_dir = tmp_path / "blinded_out"
    res = export_blinded_corpus(
        corpus_root=str(corpus_dir),
        output_dir=str(out_dir),
        languages=["python"],
        mode="anonymize",
        seed=123,
    )

    assert res["files_exported"] == 1
    assert res["gold_findings"] == 1
    manifest_path = Path(res["manifest"])
    assert manifest_path.is_file()

    manifest_data = json.loads(manifest_path.read_text())
    assert manifest_data["total_files_exported"] == 1
    assert manifest_data["entries"][0]["finding_rules"] == ["CWE-089"]

    blinded_sarif_path = Path(res["blinded_sarif"])
    assert blinded_sarif_path.is_file()
    blinded_sarif_data = json.loads(blinded_sarif_path.read_text())
    assert len(blinded_sarif_data["runs"][0]["results"]) == 1
    assert blinded_sarif_data["runs"][0]["results"][0]["ruleId"] == "CWE-089"


def test_metadata_written_to_separate_dir(tmp_path):
    corpus_dir = tmp_path / "corpus"
    py_dir = corpus_dir / "python" / "cwe-089-sql-injection"
    py_dir.mkdir(parents=True, exist_ok=True)
    (py_dir / "vuln_variant_1.py").write_text("def get_user(val):\n    # GOLD: CWE-089\n    pass\n")

    out_dir = tmp_path / "blinded_out"
    meta_dir = tmp_path / "metadata_out"

    res = export_blinded_corpus(
        corpus_root=str(corpus_dir),
        output_dir=str(out_dir),
        metadata_dir=str(meta_dir),
        languages=["python"],
        mode="strip_only",
    )

    manifest_path = Path(res["manifest"])
    blinded_sarif_path = Path(res["blinded_sarif"])

    assert manifest_path.parent == meta_dir
    assert blinded_sarif_path.parent == meta_dir
    assert (meta_dir / "manifest.json").is_file()
    assert (meta_dir / "gold.blinded.sarif.json").is_file()
    assert not (out_dir / "manifest.json").exists()
    assert not (out_dir / "gold.blinded.sarif.json").exists()


def test_block_comment_marker_stripped():
    source = (
        "/* GOLD: CWE-089 */\n"
        "int query_user(const char *input) {\n"
        "    return 0;\n"
        "}\n"
    )
    stripped = strip_markers_from_source(source)
    assert "/* GOLD: CWE-089 */" not in stripped
    assert stripped.startswith("\n")
    assert "int query_user" in stripped
    assert len(source.splitlines()) == len(stripped.splitlines())


def test_four_digit_cwe_marker_stripped():
    source = (
        "def export_csv(rows):\n"
        "    # GOLD: CWE-1236\n"
        "    return rows\n"
    )
    stripped = strip_markers_from_source(source)
    assert "# GOLD: CWE-1236" not in stripped
    assert "\n\n" in stripped
    assert "def export_csv" in stripped
    assert len(source.splitlines()) == len(stripped.splitlines())

