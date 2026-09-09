import re
import subprocess

def handle_ping(raw_host: str) -> str:
    # Sanitizer Guard: Strict anchored regex match
    if not re.fullmatch(r"^[a-zA-Z0-9.-]+$", raw_host):
        raise ValueError("invalid host format")
    # Dangerous sink: shell execution
    return subprocess.check_output(f"ping -c 1 {raw_host}", shell=True).decode()
