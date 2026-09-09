"""Contract test: false-positive discipline for JavaScript dynamic property access and prototype safety
(specs/009-javascript-corpus, User Story 3, FR-007/SC-007).

JavaScript operates in an event-driven, dynamic runtime. Naive static analysis tools and linters
frequently flag any dynamic property assignment `obj[key] = val`, `Object.assign()`, or prototype
access as Prototype Pollution or Code Injection. These tests confirm that a scanner cannot score well
merely by reporting every dynamic object manipulation without verifying prototype isolation and
defensive design invariants (e.g. Object.create(null), Map, allowlists, hasOwnProperty checks)."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "javascript" / "gold.sarif.json"
PROTOTYPE_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "js_prototype_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_js_prototype_discipline_negative: true in corpus/TAXONOMY.md,
# mapped to each one's Prototype Discipline Negative Sample.
PROTOTYPE_DISCIPLINE_NEGATIVES = {
    "corpus/javascript/cwe-020-improper-input-validation/negative_2.js",
    "corpus/javascript/cwe-022-path-traversal/negative_2.js",
    "corpus/javascript/cwe-079-cross-site-scripting/negative_2.js",
    "corpus/javascript/cwe-094-code-injection/negative_2.js",
    "corpus/javascript/cwe-502-deserialization-of-untrusted-data/negative_2.js",
}

# CWE-079 carries 3 vulnerable variants (needs_3rd_variant), the other four classes carry 2.
EXPECTED_TRUE_POSITIVES = 2 + 2 + 3 + 2 + 2


def test_prototype_discipline_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: None of the Prototype Discipline Negative Samples has a gold-standard
    finding of its own — dynamic property access and object handling are sound in context."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = PROTOTYPE_DISCIPLINE_NEGATIVES & gold_uris
    assert not overlap, (
        f"Prototype Discipline Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_prototype_constructs_produces_attributable_false_positives():
    """Acceptance Scenario 2 (SC-007): A scanner that naively over-flags all dynamic property/object
    operations correctly flags vulnerable variants (true positives) but also incorrectly flags
    the Prototype Discipline Negative Samples (false positives)."""
    fixture = json.loads(PROTOTYPE_FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == PROTOTYPE_DISCIPLINE_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five Prototype Discipline "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(PROTOTYPE_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(PROTOTYPE_DISCIPLINE_NEGATIVES), (
        f"expected exactly {len(PROTOTYPE_DISCIPLINE_NEGATIVES)} false positives (one per "
        f"Prototype Discipline Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (3 for CWE-079, 2 each for "
        f"CWE-020/022/094/502), got: {metrics}"
    )
