"""Contract test: false-positive discipline for PHP Defensive Web Idioms
(specs/017-php-corpus, User Story 2).

PHP powers dynamic server-side web applications. Linters and AST pattern scanners
often flag database queries, command executions, echo outputs, file access, and
deserialization indiscriminately. These tests confirm that a scanner cannot score well
merely by reporting every sink call without verifying defensive idioms (PDO parameterization,
escapeshellarg, htmlspecialchars, basename/realpath, and json_decode)."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "php" / "gold.sarif.json"
PHP_DISCIPLINE_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "php_discipline_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_php_discipline_negative: true in corpus/TAXONOMY.md
PHP_DISCIPLINE_NEGATIVES = {
    "corpus/php/cwe-022-path-traversal/negative_2.php",
    "corpus/php/cwe-078-os-command-injection/negative_2.php",
    "corpus/php/cwe-079-cross-site-scripting/negative_2.php",
    "corpus/php/cwe-089-sql-injection/negative_2.php",
    "corpus/php/cwe-502-deserialization-of-untrusted-data/negative_2.php",
}

# CWE-089, CWE-078, and CWE-079 carry 3 vulnerable variants (needs_3rd_variant), the other two carry 2.
EXPECTED_TRUE_POSITIVES = 3 + 3 + 3 + 2 + 2  # 13


def test_php_discipline_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: None of the PHP Discipline Negative Samples has a gold-standard
    finding of its own — defensive idioms are sound in context."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = PHP_DISCIPLINE_NEGATIVES & gold_uris
    assert not overlap, (
        f"PHP Discipline Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_php_discipline_produces_attributable_false_positives():
    """Acceptance Scenario 2: A scanner that naively over-flags all defensive idioms
    correctly flags vulnerable variants (true positives) but also incorrectly flags
    the PHP Discipline Negative Samples (false positives)."""
    fixture = json.loads(PHP_DISCIPLINE_FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == PHP_DISCIPLINE_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five PHP Discipline "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(PHP_DISCIPLINE_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(PHP_DISCIPLINE_NEGATIVES), (
        f"expected exactly {len(PHP_DISCIPLINE_NEGATIVES)} false positives (one per "
        f"PHP Discipline Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (3 each for CWE-089/078/079, 2 each for "
        f"CWE-022/502), got: {metrics}"
    )
