#!/usr/bin/env python3
"""CLI tool to validate MITRE ATT&CK and ATLAS technique mappings against corpus taxonomy.

Wraps validation logic from tools.technique_mapping.
"""
import argparse
import json
import sys
from pathlib import Path

# Ensure repository root is in sys.path
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.technique_mapping import validate_technique_mapping


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate MITRE ATT&CK and ATLAS technique mapping against corpus taxonomy"
    )
    parser.add_argument(
        "--taxonomy",
        default="corpus/TAXONOMY.md",
        help="Path to corpus/TAXONOMY.md (default: corpus/TAXONOMY.md)",
    )
    parser.add_argument(
        "--mapping",
        default="corpus/TECHNIQUE_MAPPING.md",
        help="Path to corpus/TECHNIQUE_MAPPING.md (default: corpus/TECHNIQUE_MAPPING.md)",
    )
    args = parser.parse_args()

    try:
        res = validate_technique_mapping(args.taxonomy, args.mapping)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(res, indent=2))
    if res.get("unmapped") or res.get("malformed_ids"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
