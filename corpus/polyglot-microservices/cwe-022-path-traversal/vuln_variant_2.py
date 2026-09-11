"""Polyglot distributed asset loader."""
from pathlib import Path

def load_tenant_asset(base_dir: str, asset_name: str) -> str:
    # GOLD: CWE-022
    target_path = Path(base_dir) / asset_name
    return target_path.read_text(encoding="utf-8")
