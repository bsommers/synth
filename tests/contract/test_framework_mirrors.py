"""Contract test: Framework-Annotated Corpus Mirrors (specs/010-framework-mirrors).

Validates that web framework entrypoint mirrors (Python Flask, JavaScript Express,
Java Spring Boot, and Go Gin) meet synthetic corpus standards, carry genuine framework
annotations, and produce deterministic, self-consistent ground truth SARIF v2.1.0.
"""
import hashlib
import json
from pathlib import Path
import pytest

from tools.evaluate_scanner import evaluate_scanner
from tools.generate_gold import generate_gold, validate_sarif_structure

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
TAXONOMY_PATH = REPO_ROOT / "corpus" / "TAXONOMY.md"

FRAMEWORK_MIRRORS = {
    "python-flask": {
        "classes": 10,
        "findings": 39,
        "required_annotation": "@app.route",
        "sha256": "866b2d0671d92f20db8960e63eba7de99aaaaafabf20eb59c11794e17345543e",
    },
    "javascript-express": {
        "classes": 10,
        "findings": 39,
        "required_annotation": "express",
        "sha256": "d0c69153b822b606e79923b97442725c9a281b48e201524958c79c128dfe727f",
    },
    "java-spring": {
        "classes": 10,
        "findings": 39,
        "required_annotation": "@RestController",
        "sha256": "b7b0a7e1ed6d8f8df1b1b9958f08188bd45bfb6f34fa2a9e866b5eadc9d5826d",
    },
    "go-gin": {
        "classes": 10,
        "findings": 39,
        "required_annotation": "gin.Context",
        "sha256": "289916001ef3ed69c1fff2ec4e612a6a4eb70d053398efc5a7909dac51de6be0",
    },
    "csharp-aspnet": {
        "classes": 10,
        "findings": 39,
        "required_annotation": "[ApiController]",
        "sha256": "89f438a407f34d3257724cda7415ab1ebf11ad7359275fc69eb9dbe2cc4dd40d",
    },
}


@pytest.mark.parametrize("mirror_name,expected", sorted(FRAMEWORK_MIRRORS.items()))
def test_framework_mirror_self_consistency(mirror_name, expected):
    """Verifies that framework mirror SARIF generation is valid SARIF v2.1.0 and 100% self-consistent."""
    root_dir = REPO_ROOT / "corpus" / mirror_name
    assert root_dir.exists(), f"Framework mirror directory missing: {root_dir}"

    result = generate_gold(str(root_dir), needs_3rd_variant={"CWE-078", "CWE-079", "CWE-089"})
    assert result["classes_found"] == expected["classes"]
    assert result["findings_written"] == expected["findings"]

    gold_path = root_dir / "gold.sarif.json"
    actual_sha = hashlib.sha256(gold_path.read_bytes()).hexdigest()
    assert actual_sha == expected["sha256"], f"{mirror_name} gold hash drifted"
    doc = json.loads(gold_path.read_text(encoding="utf-8"))
    validate_sarif_structure(doc)

    eval_result = evaluate_scanner(str(gold_path), str(gold_path))
    metrics = eval_result["metrics"]
    assert metrics["Precision"] == 1.0
    assert metrics["Recall"] == 1.0
    assert metrics["False_Positives"] == 0
    assert metrics["False_Negatives"] == 0
    assert metrics["True_Positives"] == expected["findings"]


@pytest.mark.parametrize("mirror_name,expected", sorted(FRAMEWORK_MIRRORS.items()))
def test_framework_mirror_contains_framework_annotations(mirror_name, expected):
    """Verifies that every sample in the framework mirror contains the required framework decorators/types."""
    root_dir = REPO_ROOT / "corpus" / mirror_name
    required = expected["required_annotation"]
    
    for sample in root_dir.glob("cwe-*/*.*"):
        if sample.name == "gold.sarif.json" or sample.is_dir():
            continue
        text = sample.read_text(encoding="utf-8")
        assert required in text, (
            f"{sample}: missing expected framework annotation '{required}'"
        )


def test_java_spring_top_level_classes_package_private():
    """Java Spring samples must have package-private top-level classes to match filename rules (#67)."""
    root_dir = REPO_ROOT / "corpus" / "java-spring"
    violating_files = []
    for java_file in root_dir.glob("cwe-*/*.java"):
        for lineno, line in enumerate(java_file.read_text(encoding="utf-8").splitlines(), start=1):
            if line.startswith("public class "):
                violating_files.append(f"{java_file.relative_to(REPO_ROOT)}:{lineno}: {line}")
    assert not violating_files, "Found public class declarations in java-spring:\n" + "\n".join(violating_files)


def test_framework_manifests_exist():
    """Framework mirror suites must contain valid build/dependency manifests (#73)."""
    go_mod = REPO_ROOT / "corpus" / "go-gin" / "go.mod"
    assert go_mod.is_file(), "corpus/go-gin/go.mod is missing"
    assert "module github.com/synth/go-gin" in go_mod.read_text(encoding="utf-8")

    pkg_json = REPO_ROOT / "corpus" / "javascript-express" / "package.json"
    assert pkg_json.is_file(), "corpus/javascript-express/package.json is missing"
    pkg_data = json.loads(pkg_json.read_text(encoding="utf-8"))
    assert pkg_data.get("name") == "synth-express"
    assert "express" in pkg_data.get("dependencies", {})

    csproj = REPO_ROOT / "corpus" / "csharp-aspnet" / "App.csproj"
    assert csproj.is_file(), "corpus/csharp-aspnet/App.csproj is missing"
    assert '<Project Sdk="Microsoft.NET.Sdk.Web">' in csproj.read_text(encoding="utf-8")

