# [bug] CWD-Dependent Path Normalization in generate_gold.py

## Problem
In `tools/generate_gold.py` (lines 188-193, 469-470), relative path calculations rely on `Path.cwd()` instead of anchoring to the repository root. When `generate_gold.py` is invoked from any directory other than repository root, artifactLocation URIs in `gold.sarif.json` become absolute host filesystem paths (e.g. `/home/.../corpus/...`), breaking SARIF cross-machine portability and leading to evaluator mismatch.

## Proposed fix
Anchor relative path resolution to `Path(__file__).resolve().parent.parent` in `tools/generate_gold.py`:
```python
def _uri_for(path: Path, repo_root: Optional[Path] = None) -> str:
    base = repo_root if repo_root is not None else Path(__file__).resolve().parent.parent
    try:
        return str(path.relative_to(base)).replace("\\", "/")
    except ValueError:
        return str(path).replace("\\", "/")
```
Add regression test ensuring identical relative URIs regardless of working directory.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
