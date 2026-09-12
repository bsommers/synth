# [bug] Blinding Exporter Writes Gold Answer Keys into Evaluated Agent Workspace

## Problem
`tools/export_blinded.py:135-150` writes `manifest.json` and `gold.blinded.sarif.json` directly into the blinded output directory. LLM agents with file exploration tools (`grep`, `glob`, `find`) can inspect the workspace root, read the ground truth answer key, and achieve artificial 100% recall.

## Proposed fix
Decouple ground truth metadata from the exported workspace by writing the manifest and SARIF to a separate `--eval-metadata-dir` path.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
