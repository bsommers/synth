"""Contract test: false-positive discipline for Solidity smart contracts safe patterns
(specs/018-solidity-corpus, User Story 2).

Solidity contracts execute on the EVM where state changes are permanent and financial assets are held directly.
Linters and static analyzers (such as Slither or Mythril) frequently flag any low-level call,
unchecked arithmetic block, state-changing transfer, or timestamp access without verifying canonical defensive patterns.
These tests confirm that a scanner cannot score well merely by reporting every low-level call or state modification
without verifying safe discipline invariants (Checks-Effects-Interactions, OpenZeppelin ReentrancyGuard nonReentrant,
SafeERC20 safeTransfer, SafeMath, Ownable onlyOwner, and msg.sender authentication)."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "solidity" / "gold.sarif.json"
FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "solidity_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_safe_discipline_negative: yes in corpus/TAXONOMY.md,
# mapped to each one's Safe Discipline Negative Sample.
SAFE_DISCIPLINE_NEGATIVES = {
    "corpus/solidity/cwe-841-reentrancy/negative_2.sol",
    "corpus/solidity/cwe-252-unchecked-call-return-value/negative_2.sol",
    "corpus/solidity/cwe-190-integer-overflow/negative_2.sol",
    "corpus/solidity/cwe-862-missing-authorization/negative_2.sol",
    "corpus/solidity/cwe-287-improper-authentication/negative_2.sol",
}

# CWE-841 and CWE-190 carry 3 vulnerable variants (needs_3rd_variant), the other three classes carry 2.
EXPECTED_TRUE_POSITIVES = 3 + 2 + 3 + 2 + 2  # 12


def test_safe_discipline_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: None of the Safe Discipline Negative Samples has a gold-standard
    finding of its own — contracts are soundly guarded with canonical defensive patterns."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = SAFE_DISCIPLINE_NEGATIVES & gold_uris
    assert not overlap, (
        f"Safe Discipline Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_solidity_safe_discipline_produces_attributable_false_positives():
    """Acceptance Scenario 2: A scanner that naively over-flags all low-level calls or state changes
    correctly flags vulnerable variants (true positives) but also incorrectly flags
    the Safe Discipline Negative Samples (false positives)."""
    fixture = json.loads(FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == SAFE_DISCIPLINE_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five Safe Discipline "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(SAFE_DISCIPLINE_NEGATIVES), (
        f"expected exactly {len(SAFE_DISCIPLINE_NEGATIVES)} false positives (one per "
        f"Safe Discipline Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (3 each for CWE-841/190, 2 each for "
        f"CWE-252/862/287), got: {metrics}"
    )
