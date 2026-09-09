import os

BASE_DIR = "/var/data"

def handle_read(raw_relpath: str) -> str:
    # Sanitizer Guard: Canonicalization + boundary prefix check
    target = os.path.abspath(os.path.join(BASE_DIR, raw_relpath))
    if not target.startswith(os.path.abspath(BASE_DIR) + os.sep):
        raise PermissionError("path traversal detected")
    # Dangerous sink: file read
    return open(target, "r").read()
