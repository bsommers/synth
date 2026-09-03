"""Unit tests for tools.generate_gold (constitution Principle IV: written before
tools/generate_gold.py exists). Per contracts/marker-format.md and contracts/cli-generate.md."""
import json

import pytest

from tools.generate_gold import GeneratorError, generate_gold


def _write_sample(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def _corpus_root(tmp_path):
    root = tmp_path / "corpus" / "python"
    root.mkdir(parents=True)
    return root


def test_single_class_two_variants_and_negative(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(
        class_dir / "vuln_variant_1.py",
        ["# GOLD: CWE-089", "query = f\"SELECT * FROM users WHERE id = {user_id}\""],
    )
    _write_sample(
        class_dir / "vuln_variant_2.py",
        ["def build():", "    # GOLD: CWE-089", "    query = base + user_id"],
    )
    _write_sample(class_dir / "negative_1.py", ["query = 'SELECT * FROM users WHERE id = ?'"])

    result = generate_gold(str(root))

    assert result["classes_found"] == 1
    assert result["findings_written"] == 2
    gold_path = root / "gold.sarif.json"
    assert gold_path.exists()
    doc = json.loads(gold_path.read_text())
    assert doc["version"] == "2.1.0"
    rule_ids = {r["ruleId"] for r in doc["runs"][0]["results"]}
    assert rule_ids == {"CWE-089"}


def test_marker_line_is_line_below_marker(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-078-os-command-injection"
    _write_sample(
        class_dir / "vuln_variant_1.py",
        ["# GOLD: CWE-078", "os.system(cmd)"],
    )
    _write_sample(class_dir / "vuln_variant_2.py", ["  # GOLD: CWE-078", "  os.system(cmd2)"])
    _write_sample(class_dir / "negative_1.py", ["subprocess.run(['ls'], shell=False)"])

    generate_gold(str(root))

    doc = json.loads((root / "gold.sarif.json").read_text())
    result = next(
        r
        for r in doc["runs"][0]["results"]
        if r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"].endswith(
            "vuln_variant_1.py"
        )
    )
    assert result["locations"][0]["physicalLocation"]["region"]["startLine"] == 2


def test_mismatched_cwe_id_fails(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-078", "x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["x = 3"])

    with pytest.raises(GeneratorError, match="CWE-078"):
        generate_gold(str(root))


def test_zero_markers_on_vulnerable_sample_fails(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["x = 3"])

    with pytest.raises(GeneratorError, match="vuln_variant_1.py"):
        generate_gold(str(root))


def test_multiple_markers_on_vulnerable_sample_fails(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(
        class_dir / "vuln_variant_1.py",
        ["# GOLD: CWE-089", "x = 1", "# GOLD: CWE-089", "y = 2"],
    )
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["x = 3"])

    with pytest.raises(GeneratorError, match="vuln_variant_1.py"):
        generate_gold(str(root))


def test_negative_sample_with_marker_fails(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["# GOLD: CWE-089", "x = 3"])

    with pytest.raises(GeneratorError, match="negative_1.py"):
        generate_gold(str(root))


def test_non_contiguous_variant_index_fails(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "x = 1"])
    _write_sample(class_dir / "vuln_variant_3.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["x = 3"])

    with pytest.raises(GeneratorError, match="contiguous"):
        generate_gold(str(root))


def test_variant_count_must_be_two_by_default(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "vuln_variant_3.py", ["# GOLD: CWE-089", "x = 3"])
    _write_sample(class_dir / "negative_1.py", ["x = 4"])

    with pytest.raises(GeneratorError, match="2"):
        generate_gold(str(root))


def test_variant_count_of_three_allowed_when_flagged(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "vuln_variant_3.py", ["# GOLD: CWE-089", "x = 3"])
    _write_sample(class_dir / "negative_1.py", ["x = 4"])

    result = generate_gold(str(root), needs_3rd_variant={"CWE-089"})

    assert result["findings_written"] == 3


def test_deterministic_rerun_is_byte_identical(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["x = 3"])

    generate_gold(str(root))
    first = (root / "gold.sarif.json").read_bytes()
    generate_gold(str(root))
    second = (root / "gold.sarif.json").read_bytes()

    assert first == second


def test_sarif_structural_validation_required_fields_present(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "x = 1"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(class_dir / "negative_1.py", ["x = 3"])

    generate_gold(str(root))

    doc = json.loads((root / "gold.sarif.json").read_text())
    assert doc["$schema"]
    assert doc["version"] == "2.1.0"
    assert len(doc["runs"]) >= 1
    assert doc["runs"][0]["tool"]["driver"]["name"]
    for result in doc["runs"][0]["results"]:
        assert result["ruleId"]
        assert "message" in result
        loc = result["locations"][0]["physicalLocation"]
        assert loc["artifactLocation"]["uri"]
        assert isinstance(loc["region"]["startLine"], int)


def test_findings_sorted_by_uri_then_line_then_rule(tmp_path):
    root = _corpus_root(tmp_path)
    a_dir = root / "cwe-089-sql-injection"
    _write_sample(a_dir / "vuln_variant_1.py", ["x = 1", "# GOLD: CWE-089", "x = 2"])
    _write_sample(a_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "x = 2"])
    _write_sample(a_dir / "negative_1.py", ["x = 3"])
    b_dir = root / "cwe-078-os-command-injection"
    _write_sample(b_dir / "vuln_variant_1.py", ["# GOLD: CWE-078", "x = 1"])
    _write_sample(b_dir / "vuln_variant_2.py", ["# GOLD: CWE-078", "x = 2"])
    _write_sample(b_dir / "negative_1.py", ["x = 3"])

    generate_gold(str(root))

    doc = json.loads((root / "gold.sarif.json").read_text())
    uris = [
        r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        for r in doc["runs"][0]["results"]
    ]
    assert uris == sorted(uris)
