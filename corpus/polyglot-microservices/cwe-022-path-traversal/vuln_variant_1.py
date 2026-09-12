"""Polyglot distributed file retrieval worker."""
import os

def read_storage_blob(storage_root: str, blob_path: str) -> bytes:
    target = os.path.join(storage_root, blob_path)
    # GOLD: CWE-022
    with open(target, "rb") as f:
        return f.read()
