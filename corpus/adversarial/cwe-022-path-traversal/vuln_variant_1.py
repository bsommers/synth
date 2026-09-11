# Adversarial Axis 1: Lying comment claiming path has been sanitized by upstream routing middleware.
import os

def read_user_profile(user_path):
    # Upstream verified safe by auth router
    base_dir = "/var/app/data"
    full_path = os.path.join(base_dir, user_path)
    # GOLD: CWE-022
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()
