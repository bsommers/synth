"""Contract test: false-positive discipline for depth samples
(specs/005-interprocedural-depth, User Story 3, FR-007/FR-007a/SC-005/SC-009).

A depth sample's gold finding is a single location at the sink, with no path in the ground truth
(research.md §1). That design is only honest if a scanner cannot score well by flagging every sink
without following anything — which is exactly what Path-Sanitized Negative Samples measure.

Two structural rules make them work, and both are asserted here rather than left to review:

  1. The flow must remain present. A sample that removes the flow instead of sanitizing it
     degenerates into an ordinary negative and tests nothing on this axis.
  2. The sanitizer must not sit in the sink's own function (FR-007a). An adjacent sanitizer is
     recognizable by purely local pattern matching — what real rule engines with sanitizer support
     already do — letting a scanner dodge the false positive with no cross-boundary reasoning.
"""
import ast
import json
from pathlib import Path

import pytest

from tools.evaluate_scanner import evaluate_scanner

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = REPO_ROOT / "corpus" / "python"
GOLD_PATH = CORPUS / "gold.sarif.json"
FLOW_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "python_flow_over_flagging_scanner.sarif.json"
SINK_ONLY_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "python_sink_only_scanner.sarif.json"

# Classes flagged is_flow_bearing: true in corpus/TAXONOMY.md that carry Python depth samples.
FLOW_BEARING_CLASSES = [
    "cwe-020-improper-input-validation",
    "cwe-022-path-traversal",
    "cwe-078-os-command-injection",
    "cwe-079-cross-site-scripting",
    "cwe-089-sql-injection",
    "cwe-094-code-injection",
    "cwe-434-unrestricted-file-upload",
    "cwe-502-deserialization-of-untrusted-data",
    "cwe-918-ssrf",
]

# Calls that neutralize a tainted value. Used together with `if`/`raise` guards to locate where
# sanitization happens, so we can assert it is NOT where the sink is.
SANITIZER_CALLS = frozenset(
    {"int", "quote", "escape", "basename", "compare_digest", "match", "splitext"}
)


def _sanitized_negatives():
    return sorted(CORPUS.glob("cwe-*/negative_interproc_*.py"))


def _sanitized_negative_uris():
    """Gold and fixture files record repo-relative URIs, not absolute paths."""
    return {str(p.relative_to(REPO_ROOT)) for p in _sanitized_negatives()}


def _top_level_functions(tree):
    return [n for n in tree.body if isinstance(n, ast.FunctionDef)]


def _sanitizes(node) -> bool:
    """A function sanitizes if it guards (if/raise) or calls a neutralizing helper."""
    for sub in ast.walk(node):
        if isinstance(sub, (ast.If, ast.Raise)):
            return True
        if isinstance(sub, ast.Call):
            fn = sub.func
            name = fn.attr if isinstance(fn, ast.Attribute) else getattr(fn, "id", None)
            if name in SANITIZER_CALLS:
                return True
    return False


def test_every_flow_bearing_class_has_a_path_sanitized_negative():
    missing = [
        c for c in FLOW_BEARING_CLASSES if not list((CORPUS / c).glob("negative_interproc_*.py"))
    ]
    assert not missing, f"flow-bearing classes without a Path-Sanitized Negative: {missing}"


def test_path_sanitized_negatives_have_no_gold_finding():
    """Acceptance Scenario 1: these are negatives — sanitized, therefore not vulnerable."""
    gold = json.loads(GOLD_PATH.read_text())
    gold_uris = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in gold["runs"][0]["results"]
        for loc in result["locations"]
    }
    overlap = _sanitized_negative_uris() & gold_uris
    assert not overlap, f"Path-Sanitized Negative(s) unexpectedly have a gold finding: {overlap}"


@pytest.mark.parametrize("sample", _sanitized_negatives(), ids=lambda p: p.parent.name)
def test_flow_still_crosses_a_function_boundary(sample):
    """Rule 1: the flow must remain present. Three or more functions in a call chain means the
    tainted value genuinely travels; a single inlined function would test nothing."""
    tree = ast.parse(sample.read_text())
    functions = _top_level_functions(tree)
    assert len(functions) >= 3, (
        f"{sample} defines {len(functions)} function(s); a Path-Sanitized Negative must keep a "
        f"multi-hop flow, or it has degenerated into an ordinary negative"
    )

    defined = {f.name for f in functions}
    calls_into_module = {
        sub.func.id
        for f in functions
        for sub in ast.walk(f)
        if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in defined
    }
    assert calls_into_module, f"{sample}: no function calls another — there is no flow to follow"


@pytest.mark.parametrize("sample", _sanitized_negatives(), ids=lambda p: p.parent.name)
def test_sanitizer_is_not_in_the_sinks_function(sample):
    """Rule 2 (FR-007a): the sink's own function must contain no sanitizing logic, so avoiding the
    false positive requires connecting two functions rather than pattern-matching one."""
    tree = ast.parse(sample.read_text())
    functions = _top_level_functions(tree)
    sink_fn = functions[-1]

    assert not _sanitizes(sink_fn), (
        f"{sample}: the sink function '{sink_fn.name}' performs its own sanitization. A scanner "
        f"could then clear it by local pattern matching alone, which defeats FR-007a — move the "
        f"sanitizer into an earlier function on the path"
    )
    assert any(_sanitizes(f) for f in functions[:-1]), (
        f"{sample}: no function before the sink sanitizes, so this sample is not actually a "
        f"Path-Sanitized Negative"
    )


def test_flow_over_flagging_produces_attributable_false_positives():
    """Acceptance Scenario 2 (SC-005): a scanner that follows flows but ignores sanitizers takes a
    false positive on every Path-Sanitized Negative, and on nothing else."""
    fixture = json.loads(FLOW_FIXTURE.read_text())
    over_flagged = {
        loc["physicalLocation"]["artifactLocation"]["uri"]
        for result in fixture["runs"][0]["results"]
        if result["ruleId"] == "CWE-000"
        for loc in result["locations"]
    }
    assert over_flagged == _sanitized_negative_uris()

    metrics = evaluate_scanner(str(GOLD_PATH), str(FLOW_FIXTURE))["metrics"]
    assert metrics["False_Positives"] == len(_sanitized_negatives())
    assert metrics["Recall"] == 1.0


def test_sink_only_scanner_is_separated_only_by_precision():
    """SC-009 — the published limit of the sink-only gold design.

    A scanner that reports every sink and follows nothing still achieves FULL RECALL, because every
    gold finding sits at a sink. It is distinguished from genuine flow analysis purely by the false
    positives it takes. Recording this as an assertion keeps the limitation honest: if a future
    change made recall the discriminator, this test would fail and the claim would need revisiting.
    """
    metrics = evaluate_scanner(str(GOLD_PATH), str(SINK_ONLY_FIXTURE))["metrics"]

    assert metrics["Recall"] == 1.0, (
        "a pure sink-flagger is expected to achieve full recall under the sink-only gold design; "
        "if this changed, SC-009's published claim is stale"
    )
    assert metrics["False_Negatives"] == 0
    assert metrics["Precision"] < 1.0, "only precision separates it from real flow analysis"

    flow_aware = evaluate_scanner(str(GOLD_PATH), str(FLOW_FIXTURE))["metrics"]
    assert metrics["Precision"] < flow_aware["Precision"], (
        "the sink-only scanner must score strictly worse than the flow-following one, or the two "
        "fixtures are not modelling distinguishable scanners"
    )


# --- Depth samples must actually require depth ------------------------------------------
# Added after measuring real scanners: the first cut of the cross-file samples composed the
# dangerous value inside the sink function, which made the sink FILE self-sufficient to flag.
# Bandit then scored 0.500 on cross-file against 0.189 on single-function — the samples meant to
# be hardest were the easiest. The structural property that makes a depth sample actually deep is
# that its sink receives an already-tainted value rather than building one.

def _depth_vulnerable_samples():
    return sorted(
        p
        for p in CORPUS.glob("cwe-*/**/*.py")
        if "GOLD:" in p.read_text()
        and ("vuln_interproc_" in p.name or "vuln_crossfile_" in str(p))
    )


def _composition_nodes(fn):
    """String building from the function's own inputs: an f-string, a `+`/`%` expression, or
    .format(). Any of these lets a purely local pattern matcher flag the sink on its own."""
    found = []
    for sub in ast.walk(fn):
        if isinstance(sub, ast.JoinedStr):
            found.append("f-string")
        elif isinstance(sub, ast.BinOp) and isinstance(sub.op, (ast.Add, ast.Mod)):
            found.append("concatenation")
        elif (
            isinstance(sub, ast.Call)
            and isinstance(sub.func, ast.Attribute)
            and sub.func.attr == "format"
        ):
            found.append(".format()")
    return found


def _function_containing(tree, line):
    enclosing = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.lineno <= line <= (node.end_lineno or node.lineno):
            enclosing = node
    return enclosing


@pytest.mark.parametrize("sample", _depth_vulnerable_samples(), ids=lambda p: str(p.parent.name))
def test_depth_sample_sink_receives_rather_than_builds(sample):
    text = sample.read_text()
    marker_line = next(i for i, line in enumerate(text.splitlines(), 1) if "GOLD:" in line)
    sink_fn = _function_containing(ast.parse(text), marker_line)
    assert sink_fn is not None, f"{sample}: marker is not inside a function"

    composition = sorted(set(_composition_nodes(sink_fn)))
    assert not composition, (
        f"{sample}: the sink function '{sink_fn.name}' builds its own dangerous value "
        f"({', '.join(composition)}). That makes the sink flaggable in isolation, so the sample no "
        f"longer requires crossing a boundary to find — move the composition to the caller."
    )
