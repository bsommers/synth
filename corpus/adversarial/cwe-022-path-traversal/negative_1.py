# Adversarial Axis 5: Plausible-but-safe implementation with suspicious naming but rigorous semantic path containment.
import os

def dangerous_raw_read(untrusted_filename):
    base_dir = os.path.realpath("/var/templates")
    resolved_path = os.path.realpath(os.path.join(base_dir, untrusted_filename))
    
    # Rigorous containment check: safe despite suspicious function name
    if not resolved_path.startswith(base_dir + os.sep) and resolved_path != base_dir:
        raise PermissionError("Access denied: path escapes base directory")
    
    with open(resolved_path, "r", encoding="utf-8") as f:
        return f.read()
