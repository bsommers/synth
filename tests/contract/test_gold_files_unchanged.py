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
    # 006: java depth samples complete (43 -> 57 findings).
    "java": "661f814b119e5569553ef4873a213bd269c562c90a812c0a0324b962216f143c",
    # 006: go depth samples complete (43 -> 57 findings).
    "go": "c7793b9800f610ee31b7e3e93bbe2987e15850457a871797553feb4e4683c78d",
    # Updated deliberately when feature 005's depth samples landed (37 -> 50 findings), and
    # again when 5 of them were re-authored so their sinks receive rather than build the
    # dangerous value — see docs/SCANNER_COMPARISON.md.
    # This is the ONLY sanctioned hash change in that feature; the other five must not move.
    "python": "f2b94255c1d8821638fe12ac311a8f3e7c0a2e6f911e96bddfac3f4aaf3ffa70",
    # 006: rust depth samples complete (49 -> 65 findings).
    "rust": "6843dfafc7dd42da79e88c74e43c3f9251a058f8fd8a00b8113bb6c044925635",
    # 006: zig depth samples complete (49 -> 65 findings).
    "zig": "2e8a81da2f9bc12896323ac88fbcf5642c0c13390a925ad8f97b3e47e739f943",
    # 006: c depth samples complete (49 -> 65 findings).
    "c": "45e8d2492bbb72b1bc46ae75f0bd1e2b062a5fef9507386564843f371edfab9d",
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
