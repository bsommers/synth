"""Contract test: false-positive discipline for C# / .NET Safe API & Parameterization
(specs/013-csharp-corpus, User Story 2).

C# operates in the managed .NET CLR. Linters and AST pattern scanners often flag syntactic
constructs like string interpolation $"..." or process invocations regardless of whether parameters
are safely escaped or bounded. These tests confirm that a scanner cannot score well merely by
reporting every string interpolation, process launch, path resolution, or deserializer without verifying
safe API invariants (FormattableString parameterization, ArgumentList, Path.GetFullPath, System.Text.Json,
Regex timeouts)."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "csharp" / "gold.sarif.json"
SAFE_API_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "csharp_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_csharp_safe_api_negative: true in corpus/TAXONOMY.md,
# mapped to each one's Safe API Discipline Negative Sample.
SAFE_API_DISCIPLINE_NEGATIVES = {
    "corpus/csharp/cwe-020-improper-input-validation/negative_2.cs",
    "corpus/csharp/cwe-022-path-traversal/negative_2.cs",
    "corpus/csharp/cwe-078-os-command-injection/negative_2.cs",
    "corpus/csharp/cwe-089-sql-injection/negative_2.cs",
    "corpus/csharp/cwe-502-deserialization-of-untrusted-data/negative_2.cs",
}

# CWE-078 and CWE-089 carry 3 vulnerable variants (needs_3rd_variant), the other three classes carry 2.
EXPECTED_TRUE_POSITIVES = 2 + 2 + 3 + 3 + 2  # 12


def test_safe_api_discipline_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: None of the Safe API Discipline Negative Samples has a gold-standard
    finding of its own — API usage and parameterization are sound in context."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = SAFE_API_DISCIPLINE_NEGATIVES & gold_uris
    assert not overlap, (
        f"Safe API Discipline Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_csharp_safe_apis_produces_attributable_false_positives():
    """Acceptance Scenario 2: A scanner that naively over-flags all interpolations / process launches
    correctly flags vulnerable variants (true positives) but also incorrectly flags
    the Safe API Discipline Negative Samples (false positives)."""
    fixture = json.loads(SAFE_API_FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == SAFE_API_DISCIPLINE_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five Safe API Discipline "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(SAFE_API_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(SAFE_API_DISCIPLINE_NEGATIVES), (
        f"expected exactly {len(SAFE_API_DISCIPLINE_NEGATIVES)} false positives (one per "
        f"Safe API Discipline Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (3 each for CWE-078/089, 2 each for "
        f"CWE-020/022/502), got: {metrics}"
    )
