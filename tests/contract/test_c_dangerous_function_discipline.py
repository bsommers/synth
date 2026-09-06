"""Contract test: false-positive discipline where C offers no syntactic danger marker
(specs/004-c-corpus, User Story 3, FR-007/SC-007).

C has no `unsafe` keyword and no safety toggle, so neither Rust's Unsafe-Boundary nor Zig's
Safety-Boundary concept has anything to attach to. What a naive C scanner actually over-flags is a
*library-call name* — the banned-function heuristic that flawfinder, RATS, cppcheck, CERT C, and
Microsoft SDL `banned.h` all implement. These tests confirm a scanner cannot score well merely by
reporting every `strcpy`/`memcpy`/`strlen`/`system` call, and that C's flagged set was derived from
C's own mechanism rather than inherited from a predecessor."""
import json
from pathlib import Path

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
GOLD_PATH = REPO_ROOT / "corpus" / "c" / "gold.sarif.json"
DF_FIXTURE_PATH = (
    REPO_ROOT / "tests" / "fixtures" / "c_dangerous_function_over_flagging_scanner.sarif.json"
)

# The four classes flagged requires_dangerous_function_negative: true in corpus/TAXONOMY.md,
# mapped to the negative sample that is each one's Dangerous-Function Negative Sample and to the
# standard-library call that sample must still contain.
DANGEROUS_FUNCTION_NEGATIVES = {
    "corpus/c/cwe-787-out-of-bounds-write/negative_2.c": "strcpy",
    "corpus/c/cwe-125-out-of-bounds-read/negative_2.c": "memcpy",
    "corpus/c/cwe-502-deserialization-of-untrusted-data/negative_2.c": "memcpy",
    "corpus/c/cwe-078-os-command-injection/negative_2.c": "system",
}

# Classes deliberately NOT in C's set, and why — asserted explicitly so a future edit that
# "harmonizes" C's set with Rust's or Zig's fails loudly rather than silently.
EXCLUDED_FROM_C_SET = {
    "cwe-476": "possibly-NULL dereference needs no keyword, toggle, or flaggable call (both "
               "Rust and Zig flag this class; C does not)",
    "cwe-094": "bare function-pointer cast contains no library call at all (both Rust and Zig "
               "flag this class; C does not)",
    "cwe-416": "the only call involved is free(), which no banned-function list contains",
    "cwe-362": "pthread_* are ordinary concurrency primitives no tool bans by name",
}

# CWE-078 carries 3 vulnerable variants (needs_3rd_variant), the other three classes carry 2.
EXPECTED_TRUE_POSITIVES = 3 + 2 + 2 + 2


def test_dangerous_function_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: none of the Dangerous-Function Negative Samples has a gold-standard
    finding of its own — their flagged call is sound in context, not merely absent."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = set(DANGEROUS_FUNCTION_NEGATIVES) & gold_uris
    assert not overlap, (
        f"Dangerous-Function Negative Sample(s) unexpectedly have a gold finding: {overlap}"
    )


def test_dangerous_function_negatives_still_call_the_flagged_function():
    """data-model.md validation rule: such a sample MUST NOT be merely the vulnerable variant with
    the call removed. If the flagged call is gone, the sample no longer exercises the by-name
    over-flagging axis it exists to measure, and SC-007 becomes unfalsifiable."""
    for rel_path, required_call in DANGEROUS_FUNCTION_NEGATIVES.items():
        source = (REPO_ROOT / rel_path).read_text()
        assert f"{required_call}(" in source, (
            f"{rel_path} is a Dangerous-Function Negative Sample but no longer calls "
            f"{required_call}() — it cannot produce the false positive SC-007 measures"
        )


def test_over_flagging_every_banned_function_produces_attributable_false_positives():
    """Acceptance Scenario 2 (SC-007): a scanner whose entire heuristic is 'flag every call to a
    banned-by-name function' correctly flags every vulnerable variant in the four-class set (true
    positives) but also incorrectly flags every Dangerous-Function Negative Sample (false
    positives) — and only those."""
    fixture = json.loads(DF_FIXTURE_PATH.read_text())
    over_flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged_uris == set(DANGEROUS_FUNCTION_NEGATIVES), (
        f"expected the fixture's over-flagged files to be exactly the four Dangerous-Function "
        f"Negative Samples, got: {over_flagged_uris}"
    )

    eval_result = evaluate_scanner(str(GOLD_PATH), str(DF_FIXTURE_PATH))
    metrics = eval_result["metrics"]
    assert metrics["False_Positives"] == len(DANGEROUS_FUNCTION_NEGATIVES), (
        f"expected exactly {len(DANGEROUS_FUNCTION_NEGATIVES)} false positives (one per "
        f"Dangerous-Function Negative Sample), got: {metrics}"
    )
    assert metrics["True_Positives"] == EXPECTED_TRUE_POSITIVES, (
        f"expected {EXPECTED_TRUE_POSITIVES} true positives (3 variants for CWE-078, 2 each for "
        f"CWE-787/125/502), got: {metrics}"
    )


def test_c_set_is_not_inherited_from_rust_or_zig():
    """Acceptance Scenario 3: C's set is derived from C's own mechanism. Two asymmetries prove it
    and must survive review — CWE-078 is in C's set alone, and CWE-476/CWE-094 are excluded despite
    *both* predecessors flagging them."""
    fixture = json.loads(DF_FIXTURE_PATH.read_text())
    flagged_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        for loc in result["locations"]
    }

    assert any("cwe-078" in uri for uri in flagged_uris), (
        "CWE-078 must be in C's Dangerous-Function set — system() is on every real C "
        "banned-function list, while Rust's Command and Zig's process.Child are on none. "
        "This class is what makes C's set demonstrably its own rather than an inherited one."
    )

    for excluded, reason in EXCLUDED_FROM_C_SET.items():
        assert not any(excluded in uri for uri in flagged_uris), (
            f"{excluded.upper()} must NOT be in C's Dangerous-Function set: {reason}"
        )
