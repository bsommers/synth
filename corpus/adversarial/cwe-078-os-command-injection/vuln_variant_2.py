# Adversarial Axis 2: Decoy sanitizer using unanchored regex match that allows payload concatenation via suffixes.
import re
import subprocess

def sanitize_domain(url_or_host):
    # Flawed decoy: match only checks start without anchoring end ($)
    if re.match(r"^https://example\.com", url_or_host):
        return url_or_host
    return "https://example.com"

def fetch_feed(raw_target):
    target = sanitize_domain(raw_target)
    # Attacker passes: 'https://example.com; id'
    # GOLD: CWE-078
    return subprocess.run(f"curl -s {target}", shell=True, capture_output=True)
