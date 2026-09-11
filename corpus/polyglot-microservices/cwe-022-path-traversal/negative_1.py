"""Safe path resolution within base sandbox."""
import os
from pathlib import Path

def safe_read_storage_blob(storage_root: str, blob_name: str) -> bytes:
    base = Path(storage_root).resolve()
    target = (base / blob_name).resolve()
    if not str(target).startswith(str(base)):
        raise PermissionError("Access denied")
    return target.read_bytes()
