# Feature Specification: Automated CI Benchmark Matrix & Badges

**Feature Branch**: `specs/015-ci-benchmark-matrix`
**Status**: Draft / In Progress
**Category**: CI/CD, Benchmarking & Automation

---

## 1. Executive Summary

Synth provides a synthetic vulnerability corpus across 9 core languages, 5 framework companion mirrors, and 24 sanitizer test cases. It currently includes local evaluation tools and an HTML dashboard generator. However, benchmark evaluations, metric badge generation, and dashboard publishing are not yet automated in continuous integration.

Feature 015 delivers continuous benchmark automation and metric visibility:
1. A dedicated GitHub Actions benchmark workflow (`.github/workflows/benchmark.yml`) supporting third-party SAST scanner execution (Semgrep, Bandit, Flawfinder, Gosec, CodeQL; Flowscope excluded until upstream fixes). This workflow has scheduled triggers disabled by default and supports manual `workflow_dispatch`.
2. A pure Python standard library badge generator (`tools/generate_badges.py`) emitting both standalone SVG badges and Shields.io JSON endpoints for corpus statistics and scanner performance metrics (Precision, Recall, F1, Depth Resilience).
3. A site packaging script (`scripts/build_site.sh`) compiling a static bundle (`index.html`, language dashboards, `badges/`) ready for automated deployment to GitHub Pages.
4. Comprehensive unit and contract tests verifying badge generation, site building, and workflow integrity.

---

## 2. Requirements & User Stories

### User Story 1: Automated SAST Benchmark Execution
As a security researcher or benchmark maintainer:
I want to trigger the multi-scanner benchmark matrix in GitHub Actions on demand,
So that I can evaluate SAST engines in a clean cloud runner environment without manual local setup.

### User Story 2: Standard Library Badge Generation
As a platform maintainer:
I want to generate standalone SVG badges and Shields.io endpoint JSON files with zero external Python dependencies,
So that I can display live benchmark metrics in `README.md` and documentation while adhering strictly to Synth's zero-dependency tooling contract.

### User Story 3: GitHub Pages Dashboard Publishing
As an AppSec stakeholder:
I want the interactive benchmark dashboards and metric badges deployed to GitHub Pages,
So that the community and engineering teams can review interactive visual results online.

### User Story 4: Fast PR Gating & Isolated Workflows
As a contributor:
I want pull request CI to remain fast (<15 seconds) and isolated from long-running SAST scanner suites,
So that PR feedback remains instantaneous while benchmark automation runs separately.

---

## 3. Scope

### In Scope
- **Tooling**:
  - `tools/generate_badges.py`: Pure Python stdlib CLI for SVG and Shields.io JSON badge generation.
  - `scripts/build_site.sh`: Turnkey script to package `site/` bundle (`index.html`, language dashboards, `badges/`).
- **Workflows**:
  - `.github/workflows/ci.yml`: Updated to verify deterministic gold generation across all 9 languages + 5 framework mirrors, run `pytest`, and execute CLI smoke checks for all tools including `generate_badges.py`.
  - `.github/workflows/benchmark.yml`: Dedicated workflow for scanner execution, site packaging, and GitHub Pages publishing. Configured with `workflow_dispatch` enabled and scheduled cron triggers commented out / disabled.
- **Testing**:
  - `tests/unit/test_generate_badges.py`: Unit tests for badge rendering, metrics computation, and CLI arguments.
  - `tests/unit/test_build_site.py`: Tests for site packaging script and output artifacts.
- **Documentation**:
  - Updated `README.md`, `CLAUDE.md`, and `docs/ROADMAP.md` reflecting Feature 015 completion.

### Out of Scope
- Enabling automated scheduled cron executions in GitHub Actions by default (must remain disabled/commented out until explicitly enabled).
- Incorporating Flowscope in the CI scanner rotation until its upstream rule-loading regression is resolved.
- Third-party Python dependencies for badge or site generation.

---

## 4. Technical Architecture & Component Specification

### 4.1 Badge Generator (`tools/generate_badges.py`)
- **Dependencies**: Python standard library only (`argparse`, `json`, `pathlib`, `sys`, `xml.sax.saxutils`).
- **Metrics Computed**:
  - **Corpus**: Core languages count (9), Framework mirrors count (5), Total gold findings count, Defensive sanitizers count (24).
  - **Scanner Performance**: Precision ($P$), Recall ($R$), $F_1$ score, and Depth Resilience ratio (interproc + cross-file recall / single-function recall).
- **Output Formats**:
  - **SVG Badges**: Flat rounded-rect style, parameterized colors (brightgreen $\ge 80\%$, green $\ge 70\%$, yellow $\ge 60\%$, orange $\ge 40\%$, red $< 40\%$).
  - **Shields.io JSON**: Standard schema `{"schemaVersion": 1, "label": "...", "message": "...", "color": "..."}`.
  - **Markdown Snippets**: Formatted badge link collections for markdown integration.

### 4.2 Static Site Builder (`scripts/build_site.sh`)
- Cleanly creates `site/`.
- Generates `site/index.html` (multi-language corpus dashboard via `tools/generate_dashboard.py`).
- Generates language-specific comparison dashboards (`site/dashboard_*.html`).
- Executes `tools/generate_badges.py` targeting `site/badges/`.

### 4.3 GitHub Actions Workflow Configuration
- **Fast CI** (`.github/workflows/ci.yml`):
  - Matrix: Python 3.11, 3.12, 3.13, 3.14.
  - Steps: Checkout, setup-python, install pytest, run `pytest tests/ -v`, verify deterministic gold SARIF (9 core + 5 mirrors), validate MITRE technique mappings, tool CLI smoke tests.
- **Benchmark & Deployment** (`.github/workflows/benchmark.yml`):
  - Triggers: `workflow_dispatch` (manual UI trigger), disabled cron schedule.
  - Runner: `ubuntu-latest`.
  - Steps: Checkout, setup scanners (`scripts/setup_scanners.sh`), execute benchmarks (`scripts/run_scanners.sh`), build static site (`scripts/build_site.sh`), upload pages artifact (`actions/upload-pages-artifact@v3`), deploy to GitHub Pages (`actions/deploy-pages@v4`).

---

## 5. Verification & Acceptance Criteria

1. **Test Suite**: All tests pass (`pytest tests/ -v`).
2. **Zero Dependencies**: `tools/generate_badges.py` runs with pure standard library Python.
3. **Artifact Integrity**: `scripts/build_site.sh` generates a complete `site/` folder with valid `index.html`, dashboard files, and `badges/*.svg` / `badges/*.json` files.
4. **Deterministic Gold Generation**: Gold SARIF verification checks in CI cover all 9 core languages and all 5 framework mirrors with zero git diff.
5. **Workflow Safety**: `.github/workflows/benchmark.yml` has scheduled cron triggers disabled by default.
