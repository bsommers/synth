"""Contract test: false-positive discipline for TypeScript Type-Guard & Branded Validation
(specs/016-typescript-corpus, User Story 2).

TypeScript operates with compile-time type-safety and runtime type predicates (val is T).
Linters and AST pattern scanners often flag dynamic sinks reached through type guards
or ignore runtime branch validation. These tests confirm that a scanner cannot score well
merely by reporting every input parse or sink without verifying user-defined type-guard
predicates and branded types."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "typescript" / "gold.sarif.json"
TYPE_GUARD_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "ts_type_guard_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_ts_typeguard_discipline_negative: true in corpus/TAXONOMY.md
TYPE_GUARD_DISCIPLINE_NEGATIVES = {
    "corpus/typescript/cwe-020-improper-input-validation/negative_2.ts",
    "corpus/typescript/cwe-022-path-traversal/negative_2.ts",
    "corpus/typescript/cwe-079-cross-site-scripting/negative_2.ts",
    "corpus/typescript/cwe-094-code-injection/negative_2.ts",
    "corpus/typescript/cwe-502-deserialization-of-untrusted-data/negative_2.ts",
}

# CWE-079 carries 3 vulnerable variants (needs_3rd_variant), the other four classes carry 2.
EXPECTED_TRUE_POSITIVES = 2 + 2 + 3 + 2 + 2  # 11


def test_type_guard_discipline_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: None of the Type-Guard Discipline Negative Samples has a gold-standard
    finding of its own — validation predicates and nominal types are sound in context."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = TYPE_GUARD_DISCIPLINE_NEGATIVES & gold_uris
    assert not overlap, (
        f"Type-Guard Discipline Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_ts_type_guards_produces_attributable_false_positives():
    """Acceptance Scenario 2: A scanner that naively over-flags all type-guarded or branded validation
    correctly flags vulnerable variants (true positives) but also incorrectly flags
    the Type-Guard Discipline Negative Samples (false positives)."""
    fixture = json.loads(TYPE_GUARD_FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == TYPE_GUARD_DISCIPLINE_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five Type-Guard Discipline "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(TYPE_GUARD_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(TYPE_GUARD_DISCIPLINE_NEGATIVES), (
        f"expected exactly {len(TYPE_GUARD_DISCIPLINE_NEGATIVES)} false positives (one per "
        f"Type-Guard Discipline Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (3 for CWE-079, 2 each for "
        f"CWE-020/022/094/502), got: {metrics}"
    )
