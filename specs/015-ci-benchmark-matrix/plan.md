# Implementation Plan: Automated CI Benchmark Matrix & Badges

**Feature**: `specs/015-ci-benchmark-matrix/spec.md`
**Status**: Ready

## 1. Execution Stages

1. **Stage 1: Tooling — Badge Generator (`tools/generate_badges.py`)**:
   - Pure Python standard library only (`argparse`, `json`, `pathlib`, `sys`, `xml.sax.saxutils`).
   - Scans `corpus/` to extract corpus statistics (core language count, mirror count, gold finding counts, defensive sanitizers).
   - Reads evaluation metrics (using `tools/evaluate_scanner.py` and `tools/recall_by_shape.py` logic) from `.scanners/out/*.sarif.json` if present.
   - Generates SVG badges with accessible attributes and standardized color scale (`#4c1`, `#97ca00`, `#dfb317`, `#fe7d37`, `#e05d44`).
   - Generates Shields.io JSON endpoints (`{"schemaVersion": 1, "label": "...", "message": "...", "color": "..."}`).
   - Generates `badges.md` with embeddable Markdown snippets.
   - CLI options: `--corpus-dir`, `--scanners-dir`, `--output-dir`, `--format` (`svg`, `json`, `markdown`, `all`).

2. **Stage 2: Tooling — Static Site Builder (`scripts/build_site.sh`)**:
   - Bash script with standard error handling (`set -euo pipefail`).
   - Generates complete `site/` bundle:
     - `site/index.html` (multi-language corpus & benchmark dashboard via `tools/generate_dashboard.py`).
     - `site/dashboard_*.html` (language-specific dashboards for python, javascript, java, go, csharp, c, cpp, rust, zig, sanitizers).
     - `site/badges/` (populated via `tools/generate_badges.py`).
   - Supports `--output-dir` argument (defaulting to `site`).

3. **Stage 3: CI/CD Workflows**:
   - Update `.github/workflows/ci.yml`:
     - Expand deterministic gold verification to cover all 9 core languages and all 5 framework mirrors.
     - Add tool CLI smoke checks including `tools/generate_badges.py --help` and `scripts/build_site.sh --help`.
   - Create `.github/workflows/benchmark.yml`:
     - Configured for `workflow_dispatch` (manual execution).
     - Scheduled cron trigger commented out / disabled by default.
     - Sets up Ubuntu environment, executes `scripts/setup_scanners.sh`, runs benchmarks via `scripts/run_scanners.sh`, packages site via `scripts/build_site.sh`, and deploys via GitHub Pages actions (`upload-pages-artifact@v3` and `deploy-pages@v4`).

4. **Stage 4: Unit & Contract Tests**:
   - `tests/unit/test_generate_badges.py`:
     - SVG rendering validity, color thresholds, escape handling, Shields.io JSON format, metrics computation, CLI flags.
   - `tests/unit/test_build_site.py`:
     - Verifies `scripts/build_site.sh` creates proper file hierarchy and executes without error.

5. **Stage 5: Documentation & Integration**:
   - Update `README.md` with live badge examples and GitHub Pages link.
   - Update `CLAUDE.md` and `docs/ROADMAP.md` marking Feature 015 complete.
   - Ensure all unit, contract, and workflow tests pass cleanly.

## 2. Testing Strategy

- TDD approach for `tools/generate_badges.py`: write `tests/unit/test_generate_badges.py` first, validating SVG and JSON outputs against mocked corpus and scanner outputs.
- Test `scripts/build_site.sh` execution and verify static site generation without external network calls.
- Verify deterministic gold across all 14 targets (9 core + 5 mirrors).
