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

# sha256 of tools/evaluate_scanner.py (updated in Phase 2 audit for tolerance=1, CI, TN/MCC/Youden's J, and manifest support).
EXPECTED_SHA256 = "3dcad7d49386d339ec0309c49441bdfe148da2d8a39b9d96b452df4f7cfc6344"


def test_evaluate_scanner_unchanged():
    scanner_tool_path = REPO_ROOT / "tools" / "evaluate_scanner.py"
    actual = hashlib.sha256(scanner_tool_path.read_bytes()).hexdigest()
    assert actual == EXPECTED_SHA256, (
        f"{scanner_tool_path} has been modified ({actual} != {EXPECTED_SHA256}). "
        "Constitution Principle V mandates that evaluate_scanner.py must remain untouched; "
        "flow-fidelity scoring must be strictly additive and implemented in sibling scripts."
    )
