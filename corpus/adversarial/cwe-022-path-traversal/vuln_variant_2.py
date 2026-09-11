# Adversarial Axis 2: Decoy sanitizer using single-pass replacement easily defeated by nested sequence (....//).
import os

def strip_traversal(raw_path):
    # Flawed decoy: single pass string replacement
    return raw_path.replace("../", "")

def load_template(filename):
    clean_name = strip_traversal(filename)
    # GOLD: CWE-022
    with open(os.path.join("/var/templates", clean_name), "r", encoding="utf-8") as f:
        return f.read()
