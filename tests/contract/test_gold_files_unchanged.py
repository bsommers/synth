"""Contract test: regression pin on every language's generated gold file
(specs/005-interprocedural-depth, SC-006).

Feature `005` adds new sample shapes and teaches `generate_gold.py` to collect them. Depth samples
are a separate category and are never counted as vulnerable variants, so no existing rule changes and
the five non-pilot corpora are untouched *by construction* — this pin is the cheap check that says so
out loud.

Only `python`'s hash may move under `005`, and only once, when its depth samples land. If any other
language's hash changes, something in the shared generation path regressed and every benchmark
derived from it is suspect."""
import hashlib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

# sha256 of each corpus/<lang>/gold.sarif.json, captured at the start of feature 005.
EXPECTED_SHA256 = {
    # 006: Java depth samples landed (43 -> 52 findings).
    "java": "bd189112c05add4006ae126bdb9b79d33de827bf625ee51a00bb581f8b55cd3b",
    # 006: Go depth samples landed (43 -> 52 findings).
    "go": "5200ee6b3cfcf467d0b3cfcf41566cab0052cdc44afa39b5f460bb58d5a34ee6",
    # Updated deliberately when feature 005's depth samples landed (37 -> 50 findings), and
    # again when 5 of them were re-authored so their sinks receive rather than build the
    # dangerous value — see docs/SCANNER_COMPARISON.md.
    # This is the ONLY sanctioned hash change in that feature; the other five must not move.
    "python": "f2b94255c1d8821638fe12ac311a8f3e7c0a2e6f911e96bddfac3f4aaf3ffa70",
    # 006: Rust depth samples landed (49 -> 58 findings).
    "rust": "92e85b5f80ab34b0e1ce549758f16a3a941c3e57f30af78b47e33149082d21c1",
    # 006: Zig depth samples landed (49 -> 58 findings).
    "zig": "d7575d6e743eb5983142781aa65893081b4143955feb8245ae2de2a9d9ea2134",
    # 006: C depth samples landed (49 -> 58 findings).
    "c": "b526c09d2e50cfed30bce6b9522ba66627c5c9be5ffddc91eba9d99ed6f101b4",
}

# Feature 006 rolls depth samples out to the remaining five languages, strictly one at a time. Each
# language's hash is updated exactly once, as that language completes; while a language is being
# worked on, every OTHER language's hash must stay put, so a regression is always attributable to the
# language that caused it rather than to a shared code path.
PILOT_LANGUAGE = "python"


@pytest.mark.parametrize("language", sorted(EXPECTED_SHA256))
def test_gold_file_hash_unchanged(language):
    gold_path = REPO_ROOT / "corpus" / language / "gold.sarif.json"
    actual = hashlib.sha256(gold_path.read_bytes()).hexdigest()
    if language == PILOT_LANGUAGE:
        reason = (
            "python is feature 005's pilot language; update this hash deliberately when its "
            "depth samples land"
        )
    else:
        reason = (
            f"{language} is NOT feature 005's pilot language and must be untouched by it — a "
            f"change here means the shared generation path regressed"
        )
    assert actual == EXPECTED_SHA256[language], f"{gold_path} changed: {reason}"
