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

# sha256 of each corpus/<lang>/gold.sarif.json, updated for feature 007 (specs/007-codeflows-partial-credit).
# The only difference from feature 006 is the additive codeFlows field on depth samples (SOURCE: marker).
EXPECTED_SHA256 = {
    # Task 14: java vuln_variant_1 markers moved to sink body (57 findings).
    "java": "dd5e2d84a8474e7b804dbae337ff11e49c75b38a6966ae947cd6e01691e93604",
    # Phase 10: go taint matrix vuln_01..08 / safe_01..08 (129 findings).
    "go": "4814233054ac097dd22cec63505ad06bfb4e1514e4db13cf5b153d6a89822d7d",
    # Phase 10: python taint matrix added on top of the 007 depth samples (122 findings).
    "python": "35661b04f33736380401c1b0ebbaf4f30abef11c588d244cda08e70b96d2d519",
    # 007: rust depth samples annotated with codeFlows (65 findings).
    "rust": "aeb811992580e916ae4657933c98fa78c144e84fed446acfab70c68569929b20",
    # 007: zig depth samples annotated with codeFlows (65 findings).
    "zig": "bfaa1f55b62b576338174d2a3618f2a0ba7cbf291199edca32b92950d276dfbd",
    # 007: c depth samples annotated with codeFlows (65 findings).
    "c": "d63daf1c772ed5c07fb2c682f5c6ce66cfbbcffcec3b7f638c1fb4f3ddaf8f51",
    # 008: cpp depth samples annotated with codeFlows (65 findings).
    "cpp": "43993ddc765b1614be4d714e301ed9d187760fa569b85f2e4dd5a7f39d8e16ec",
    # Phase 10: javascript taint matrix vuln_01..08 / safe_01..08 (122 findings).
    "javascript": "e9a546d944f383ca3865bb59bf8d9b79557093c8e766e5c0f94838fab102cc5c",
    # 013: csharp depth samples annotated with codeFlows (57 findings).
    "csharp": "e1f1fefb1c8ee70f21a1d60fabe5eccac6d8c0c9ac6bceea28ab3d8ddf3b4c91",
    # Phase 10: typescript taint matrix vuln_01..08 / safe_01..08 (122 findings).
    "typescript": "547c3b8fe9d995f6de6599c819752e56794b38bf1d7880808d84ee51d774e979",
    # 017: php depth samples annotated with codeFlows (50 findings).
    "php": "4e10bedc1e6d68b5e19b7481c97a76b51d22675ddcbb00a8926b57fbd061dbb0",
    # Phase 1 statistical power expansion: solidity depth samples expanded (39 findings).
    "solidity": "e1661350c20f96d2ce07793c8b27379058da6b975f247911f6a2969e234f8dfa",
    # 019: async depth suites annotated with codeFlows (35 findings each).
    "async-python": "b3cbac822ebca7b240c956c6c3834942873eb9f0e3de1206a179428b89ab11dc",
    "async-javascript": "c6351bdc0f0fbe1169ad4a16a3448a88fae1bd2e9017c4bb4b834ad271f30d44",
    "async-go": "e3e29957ab422d5988e86f815d08b3c3a37a6f84401eb3aa607cbb9d8b3542c1",
    "async-csharp": "c788735e19a968713b18e450d13a6ce2fc0121f682d0da6e73bdc3a44b7eaecb",
    # Task 13: iac-supply-chain gold suite (6 findings).
    "iac-supply-chain": "8fc2a95be6adfd8de11811d6990a32b75a1c3bf542caf1c751d5562d92e2a184",
    # Task 14: polyglot-microservices CWE-022 marker moved to open() sink (7 findings).
    "polyglot-microservices": "d536193ed46601a03b34aa6001bb43421b503a7cb696cb9183e01405a4646694",
    # Phase 2 Tier 2 modern weakness suites.
    "crypto-jwt-ssrf": "3611b183277a17b1697d3875437c0d0fe842bae73cf4011c1e2bd9fdd92095ca",
    "concurrency-toctou": "3208b854a1a403b9756acb876795d9c6f3c47d92582645b6fc0d0777df788edc",
    "xxe-deserialization": "1ad479a0ec6ed27bbfadbf9c980c7cc818613d3fba80a12336971bee875827c2",
    "sanitizer-bypass": "b7fefa15999888d96903a7326def81619436d77879638b741ab3c9fa6ac04665",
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
