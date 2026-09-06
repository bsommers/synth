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
    "java": "920ea358c87b396883470e642329ca2a15a97a11b85592fb360fa81d233fb2e6",
    "go": "2721ccdae058cec9db465d1d0c2ecf63cd73a6995c303d8ea463bec89722c82e",
    # Updated deliberately when feature 005's depth samples landed (37 -> 50 findings), and
    # again when 5 of them were re-authored so their sinks receive rather than build the
    # dangerous value — see docs/SCANNER_COMPARISON.md.
    # This is the ONLY sanctioned hash change in that feature; the other five must not move.
    "python": "f2b94255c1d8821638fe12ac311a8f3e7c0a2e6f911e96bddfac3f4aaf3ffa70",
    "rust": "941e63613128f065612481d917289c708659da465733b038fbe796ecf597985c",
    "zig": "482e7feb2dcf692c56f68244ea6c1e8bba65b7e73649f7591f3e800cf526564f",
    "c": "c925d9d933c2385a5f5aa0c7467563f620416a6f4f25b80c36e9575128b61c0a",
}

# The pilot language for feature 005's depth samples. Its hash is expected to change exactly once,
# when those samples land; every other language's must not change at all.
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
