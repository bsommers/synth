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


# --- Depth samples: inter-procedural files and cross-file groups -------------------------
# specs/005-interprocedural-depth, research.md §4/§9. Written before the implementation.
#
# The governing rule: depth samples are a SEPARATE category from vulnerable variants. They
# produce findings, but they are never counted against a class's variant requirement — which
# is why feature 005 needs no change to that check at all (research.md §3).


def _minimal_class(class_dir):
    """A class satisfying the existing 2-variant requirement, for depth samples to be added to."""
    _write_sample(class_dir / "vuln_variant_1.py", ["# GOLD: CWE-089", "q = f'... {tainted}'"])
    _write_sample(class_dir / "vuln_variant_2.py", ["# GOLD: CWE-089", "q = base + tainted"])
    _write_sample(class_dir / "negative_1.py", ["q = 'SELECT 1'"])


def test_interproc_file_is_collected_and_yields_a_finding(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    _write_sample(
        class_dir / "vuln_interproc_1.py",
        [
            "def handle(request):",
            "    return run(request.args['q'])",
            "",
            "def run(value):",
            "    # GOLD: CWE-089",
            "    cursor.execute(f'SELECT * FROM t WHERE c = {value}')",
        ],
    )

    result = generate_gold(str(root))

    assert result["findings_written"] == 3, "the inter-procedural sample must produce a finding"
    doc = json.loads((root / "gold.sarif.json").read_text())
    uris = [
        r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        for r in doc["runs"][0]["results"]
    ]
    assert any(u.endswith("vuln_interproc_1.py") for u in uris)


def test_interproc_sample_does_not_count_toward_the_variant_requirement(tmp_path):
    """The load-bearing assertion for research.md §3: because depth samples are a separate
    category, the existing exact-equality variant check is untouched and needs no relaxing."""
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    for i in range(1, 4):
        _write_sample(
            class_dir / f"vuln_interproc_{i}.py",
            ["def a(t):", "    return b(t)", "", "def b(v):", "    # GOLD: CWE-089", "    run(v)"],
        )

    # 2 variants + 3 depth samples: the class still satisfies "exactly 2 variants".
    result = generate_gold(str(root))
    assert result["findings_written"] == 5


def test_interproc_negative_must_not_carry_a_marker(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    _write_sample(
        class_dir / "negative_interproc_1.py",
        ["def a(t):", "    return b(sanitize(t))", "", "def b(v):", "    # GOLD: CWE-089", "    run(v)"],
    )

    with pytest.raises(GeneratorError, match="MUST NOT contain a GOLD marker"):
        generate_gold(str(root))


def test_crossfile_group_yields_exactly_one_finding_at_the_sink(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    group = class_dir / "vuln_crossfile_1"
    _write_sample(
        group / "handler.py",
        ["from database import run", "", "def handle(request):", "    return run(request.args['q'])"],
    )
    _write_sample(
        group / "database.py",
        ["def run(value):", "    # GOLD: CWE-089", "    cursor.execute(f'SELECT {value}')"],
    )

    result = generate_gold(str(root))

    assert result["findings_written"] == 3, "a cross-file group is ONE logical sample"
    doc = json.loads((root / "gold.sarif.json").read_text())
    group_uris = [
        r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        for r in doc["runs"][0]["results"]
        if "vuln_crossfile_1" in r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
    ]
    assert len(group_uris) == 1
    assert group_uris[0].endswith("database.py"), "the finding belongs at the sink, not the source"


def test_crossfile_group_with_two_markers_is_rejected(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    group = class_dir / "vuln_crossfile_1"
    _write_sample(group / "handler.py", ["# GOLD: CWE-089", "run(tainted)"])
    _write_sample(group / "database.py", ["# GOLD: CWE-089", "cursor.execute(q)"])

    with pytest.raises(GeneratorError, match="exactly 1 GOLD marker"):
        generate_gold(str(root))


def test_crossfile_group_with_one_file_is_rejected(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    group = class_dir / "vuln_crossfile_1"
    _write_sample(group / "database.py", ["# GOLD: CWE-089", "cursor.execute(q)"])

    with pytest.raises(GeneratorError, match="at least 2 files"):
        generate_gold(str(root))


def test_negative_crossfile_group_with_a_marker_is_rejected(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    group = class_dir / "negative_crossfile_1"
    _write_sample(group / "handler.py", ["from database import run", "run(sanitize(t))"])
    _write_sample(group / "database.py", ["# GOLD: CWE-089", "cursor.execute(q)"])

    with pytest.raises(GeneratorError, match="MUST NOT contain a GOLD marker"):
        generate_gold(str(root))


def test_depth_sample_marker_class_must_match_its_directory(tmp_path):
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    _write_sample(
        class_dir / "vuln_interproc_1.py",
        ["def a(t):", "    return b(t)", "", "def b(v):", "    # GOLD: CWE-078", "    run(v)"],
    )

    with pytest.raises(GeneratorError, match="does not match directory class"):
        generate_gold(str(root))


def test_crossfile_group_ignores_build_artifacts(tmp_path):
    """Regression: a stray __pycache__/*.pyc inside a class directory must not break generation.

    Hit for real during 005's implementation — the group walker read every file under the group and
    died decoding a .pyc as UTF-8. Build artifacts are gitignored, but generation runs against the
    working tree, so it has to tolerate them."""
    root = _corpus_root(tmp_path)
    class_dir = root / "cwe-089-sql-injection"
    _minimal_class(class_dir)
    group = class_dir / "vuln_crossfile_1"
    _write_sample(group / "handler.py", ["from database import run", "run(tainted)"])
    _write_sample(group / "database.py", ["# GOLD: CWE-089", "cursor.execute(q)"])
    artifact = group / "__pycache__" / "database.cpython-313.pyc"
    artifact.parent.mkdir(parents=True, exist_ok=True)
    artifact.write_bytes(b"\x2b\x0e\r\n\x00\xa1\xb1\x9dj\xec\x00")

    result = generate_gold(str(root))

    assert result["findings_written"] == 3
