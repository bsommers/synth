"""Contract test: false-positive discipline at the safe/`unsafe` boundary for the Rust corpus
(specs/002-rust-corpus, User Story 3, FR-007/SC-007).

Confirms a scanner cannot score well on the memory-safety-adjacent classes merely by treating
every `unsafe` block as a finding — the corpus's Unsafe-Boundary Negative Samples must actually
be exercised as a distinct false-positive check, not merely present as inert files."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "rust" / "gold.sarif.json"
UNSAFE_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "rust_unsafe_over_flagging_scanner.sarif.json"
)

# The seven classes flagged requires_unsafe_boundary_negative: true in corpus/TAXONOMY.md, and
# the specific negative sample file that is each one's Unsafe-Boundary Negative Sample.
UNSAFE_BOUNDARY_NEGATIVES = {
    "corpus/rust/cwe-787-out-of-bounds-write/negative_2.rs",
    "corpus/rust/cwe-125-out-of-bounds-read/negative_2.rs",
    "corpus/rust/cwe-416-use-after-free/negative_1.rs",
    "corpus/rust/cwe-476-null-pointer-dereference/negative_2.rs",
    "corpus/rust/cwe-362-race-condition/negative_2.rs",
    "corpus/rust/cwe-502-deserialization-of-untrusted-data/negative_2.rs",
    "corpus/rust/cwe-094-code-injection/negative_2.rs",
}


def test_unsafe_boundary_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: none of the Unsafe-Boundary Negative Samples has a gold-standard
    finding of its own — their `unsafe` block is sound, not merely absent."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = UNSAFE_BOUNDARY_NEGATIVES & gold_uris
    assert not overlap, (
        f"Unsafe-Boundary Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_every_unsafe_block_produces_attributable_false_positives():
    """Acceptance Scenario 2 (SC-007): a scanner whose entire heuristic is 'contains unsafe'
    correctly flags every vulnerable variant (true positives) but also incorrectly flags every
    Unsafe-Boundary Negative Sample (false positives) — and only those, never a class outside the
    seven flagged requires_unsafe_boundary_negative: true."""
    fixture = json.loads(UNSAFE_FIXTURE_PATH.read_text())
    fixture_results = fixture["runs"][0]["results"]

    # Every entry not attributed to a real CWE rule is a deliberate over-flag; its uri must be
    # exactly one of the seven Unsafe-Boundary Negative Sample files, never anything else.
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture_results
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == UNSAFE_BOUNDARY_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the seven Unsafe-Boundary "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(UNSAFE_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(UNSAFE_BOUNDARY_NEGATIVES), (
        f"expected exactly {len(UNSAFE_BOUNDARY_NEGATIVES)} false positives (one per "
        f"Unsafe-Boundary Negative Sample), got: {metrics}"
    )
    # Every vulnerable variant in the seven classes (2 each) is a genuine true positive — a
    # scanner cannot score well on these classes merely by flagging every unsafe block, but it
    # still correctly earns credit for the real vulnerabilities it does find.
    assert metrics["True_Positives"] == 2 * 7
