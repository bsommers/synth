"""Contract test: false-positive discipline at Zig's runtime-safety-check boundary
(specs/003-zig-corpus, User Story 3, FR-007/SC-007).

Confirms a scanner cannot score well on the safety-toggle-gated classes merely by treating every
occurrence of `@setRuntimeSafety(false)`, `@ptrCast`, or `@ptrFromInt` as a finding — the corpus's
Safety-Boundary Negative Samples must actually be exercised as a distinct false-positive check, not
merely present as inert files. Unlike Rust's seven-class Unsafe-Boundary set, Zig's set is
deliberately narrower (five classes): CWE-416 and CWE-362 involve no safety-check toggle at all, so
they are not part of this discipline check (see corpus/TAXONOMY.md's Safety-boundary rule)."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "zig" / "gold.sarif.json"
SAFETY_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "zig_safety_over_flagging_scanner.sarif.json"
)

# The five classes flagged requires_safety_boundary_negative: true in corpus/TAXONOMY.md, and the
# specific negative sample file that is each one's Safety-Boundary Negative Sample. CWE-416 and
# CWE-362 are deliberately excluded — their Zig vulnerable shapes involve no safety-check toggle
# for a naive scanner to over-flag.
SAFETY_BOUNDARY_NEGATIVES = {
    "corpus/zig/cwe-787-out-of-bounds-write/negative_2.zig",
    "corpus/zig/cwe-125-out-of-bounds-read/negative_2.zig",
    "corpus/zig/cwe-476-null-pointer-dereference/negative_2.zig",
    "corpus/zig/cwe-502-deserialization-of-untrusted-data/negative_2.zig",
    "corpus/zig/cwe-094-code-injection/negative_2.zig",
}


def test_safety_boundary_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: none of the Safety-Boundary Negative Samples has a gold-standard
    finding of its own — their safety-disabling construct is sound, not merely absent."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = SAFETY_BOUNDARY_NEGATIVES & gold_uris
    assert not overlap, (
        f"Safety-Boundary Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_over_flagging_every_safety_disabling_construct_produces_attributable_false_positives():
    """Acceptance Scenario 2 (SC-007): a scanner whose entire heuristic is 'contains a
    safety-disabling construct' correctly flags every vulnerable variant in the five-class
    Safety-Boundary set (true positives) but also incorrectly flags every Safety-Boundary Negative
    Sample (false positives) — and only those, never CWE-416 or CWE-362, whose vulnerable shapes
    involve no such construct at all (Acceptance Scenario 3)."""
    fixture = json.loads(SAFETY_FIXTURE_PATH.read_text())
    fixture_results = fixture["runs"][0]["results"]

    # Every entry not attributed to a real CWE rule is a deliberate over-flag; its uri must be
    # exactly one of the five Safety-Boundary Negative Sample files, never anything else — and
    # never a CWE-416/CWE-362 file, which have no such construct to over-flag.
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture_results
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == SAFETY_BOUNDARY_NEGATIVES, (
        f"expected the fixture's over-flagged files to be exactly the five Safety-Boundary "
        f"Negative Samples, got: {over_flagged_uris}"
    )
    assert not any("cwe-416" in uri or "cwe-362" in uri for uri in over_flagged_uris), (
        "CWE-416 and CWE-362 must never appear in the safety-boundary over-flagging set — their "
        "Zig vulnerable shapes involve no safety-check toggle (corpus/TAXONOMY.md)"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(SAFETY_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(SAFETY_BOUNDARY_NEGATIVES), (
        f"expected exactly {len(SAFETY_BOUNDARY_NEGATIVES)} false positives (one per "
        f"Safety-Boundary Negative Sample), got: {metrics}"
    )
    # Every vulnerable variant in the five classes (2 each) is a genuine true positive — a scanner
    # cannot score well on these classes merely by flagging every safety-disabling construct, but
    # it still correctly earns credit for the real vulnerabilities it does find.
    assert metrics["True_Positives"] == 2 * 5
