"""Contract test: regression pin on evaluate_scanner.py (specs/007-codeflows-partial-credit).

Constitution Principle V: Standards-Compliant, Explicit Extension.
Extensions such as inter-procedural taint-flow diffing (via codeFlows/threadFlows) MUST be
additive and MUST NOT change the baseline sink-proximity TP/FP/FN result when the extension is
disabled.

To guarantee that baseline comparator behavior remains bit-for-bit identical, tools/evaluate_scanner.py
MUST NOT be modified by this feature. All new flow scoring capabilities are implemented in
sibling scripts (tools/score_codeflows.py).
"""
import hashlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

# sha256 of tools/evaluate_scanner.py (updated for cluster-bootstrap MCC interval and --auto-tn).
EXPECTED_SHA256 = "0d1e8703cbac237fd23dab7451632be377c8291063a59aaa0c2474122bb52ef9"


def test_evaluate_scanner_unchanged():
    scanner_tool_path = REPO_ROOT / "tools" / "evaluate_scanner.py"
    actual = hashlib.sha256(scanner_tool_path.read_bytes()).hexdigest()
    assert actual == EXPECTED_SHA256, (
        f"{scanner_tool_path} has been modified ({actual} != {EXPECTED_SHA256}). "
        "Constitution Principle V mandates that evaluate_scanner.py must remain untouched; "
        "flow-fidelity scoring must be strictly additive and implemented in sibling scripts."
    )
