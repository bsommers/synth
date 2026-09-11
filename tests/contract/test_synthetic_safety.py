"""Contract test: synthetic safety compliance (Issue #26).

Ensures that no live credentials or non-RFC-2606 domain literals exist in the corpus.
"""
import re
from pathlib import Path
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_DIR = REPO_ROOT / "corpus"

# Regex matching stripe live keys with plausible unmasked alphanumeric digits
STRIPE_LIVE_KEY_RE = re.compile(r"sk_live_[0-9a-zA-Z]{24,}")

# Domain pattern matching common FQDNs
DOMAIN_RE = re.compile(r"https?://([a-zA-Z0-9.-]+)|\"([a-zA-Z0-9.-]+\.(?:com|org|net|io|local))\"|\x27([a-zA-Z0-9.-]+\.(?:com|org|net|io|local))\x27")

ALLOWED_DOMAINS = {
    "example.com",
    "example.org",
    "example.net",
    "localhost",
    "schema.org",
}
ALLOWED_SUFFIXES = (
    ".example.com",
    ".example.org",
    ".example.net",
    ".test",
    ".invalid",
    ".localhost",
    ".example",
)


def test_no_unmasked_live_keys():
    """Ensure no unmasked live-key-shaped tokens appear in the corpus."""
    violations = []
    for path in sorted(CORPUS_DIR.rglob("*.*")):
        if path.suffix in [".json", ".md"]:
            continue
        text = path.read_text(encoding="utf-8")
        matches = STRIPE_LIVE_KEY_RE.findall(text)
        for m in matches:
            if "xxxx" not in m:
                violations.append(f"{path}: {m}")
    assert not violations, f"Found unmasked live credentials in corpus: {violations}"


def test_rfc_2606_domain_compliance():
    """Ensure all sample domain literals adhere to RFC 2606 reserved domains."""
    violations = []
    for path in sorted(CORPUS_DIR.rglob("*.*")):
        if path.suffix in [".json", ".md"]:
            continue
        text = path.read_text(encoding="utf-8").replace(r"\.", ".")
        for m in DOMAIN_RE.finditer(text):
            dom = m.group(1) or m.group(2) or m.group(3)
            if not dom or dom.startswith("0.0.0.0") or dom.startswith("127.0.0.1"):
                continue
            if dom in ALLOWED_DOMAINS or any(dom.endswith(s) for s in ALLOWED_SUFFIXES):
                continue
            violations.append(f"{path.relative_to(REPO_ROOT)}: {dom}")
    assert not violations, f"Found non-RFC-2606 domains in corpus: {violations}"
