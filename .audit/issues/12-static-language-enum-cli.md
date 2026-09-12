# [task] Dynamic Language Discovery in generate_gold.py CLI

## Problem
In `tools/generate_gold.py` (lines 434-466), the CLI argument `--language` uses a hardcoded choices tuple. Adding a new language directory or depth suite to `corpus/` causes `generate_gold.py` to fail with `invalid choice` unless the script itself is modified.

## Proposed fix
Dynamically discover subdirectories in `corpus/` (excluding `sanitizers`) to populate choices at runtime.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
