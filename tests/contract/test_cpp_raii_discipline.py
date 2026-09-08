"""Contract test: false-positive discipline for modern C++ RAII and smart-pointer encapsulation
(specs/008-cpp-corpus, User Story 3, FR-007/SC-007).

C++ blends low-level pointer arithmetic with modern RAII constructs (`std::unique_ptr`, `std::shared_ptr`,
Rule of 5 resource wrappers). Naive linters often flag raw pointer manipulation, manual allocation, or
low-level memory operations on sight. These tests confirm that a scanner cannot score well merely by
reporting every low-level pointer or memory construct without verifying RAII lifetime invariants."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "cpp" / "gold.sarif.json"
RAII_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "cpp_raii_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_raii_discipline_negative: true in corpus/TAXONOMY.md,
# mapped to each one's RAII Discipline Negative Sample.
RAII_DISCIPLINE_NEGATIVES = {
    "corpus/cpp/cwe-787-out-of-bounds-write/negative_2.cpp",
    "corpus/cpp/cwe-125-out-of-bounds-read/negative_2.cpp",
    "corpus/cpp/cwe-416-use-after-free/negative_2.cpp",
    "corpus/cpp/cwe-476-null-pointer-dereference/negative_2.cpp",
    "corpus/cpp/cwe-502-deserialization-of-untrusted-data/negative_2.cpp",
}

EXPECTED_TRUE_POSITIVES = 2 * len(RAII_DISCIPLINE_NEGATIVES)


def test_raii_discipline_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: None of the RAII Discipline Negative Samples has a gold-standard
    finding of its own — memory is managed soundly within RAII wrappers."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = RAII_DISCIPLINE_NEGATIVES & gold_uris
    assert not overlap, (
        f"RAII Discipline Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_raii_constructs_produces_attributable_false_positives():
    """Acceptance Scenario 2 (SC-007): A scanner that naively over-flags all raw pointer/memory
    operations correctly flags vulnerable variants (true positives) but also incorrectly flags
    the RAII Discipline Negative Samples (false positives)."""
    fixture = json.loads(RAII_FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == RAII_DISCIPLINE_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five RAII Discipline "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(RAII_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(RAII_DISCIPLINE_NEGATIVES), (
        f"expected exactly {len(RAII_DISCIPLINE_NEGATIVES)} false positives (one per "
        f"RAII Discipline Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (2 each for the 5 classes), got: {metrics}"
    )
