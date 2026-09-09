# Feature Specification: Interactive HTML Benchmark Dashboard Generator

**Feature Branch**: `specs/012-benchmark-dashboard`  
**Status**: In Progress  
**Category**: Tooling & Visualization  

---

## 1. Executive Summary

Synth provides rigorous, deterministic scoring of static application security testing (SAST) tools against synthetic ground truth (`tools/evaluate_scanner.py`, `tools/recall_by_shape.py`, `tools/score_codeflows.py`, `tools/technique_mapping.py`). However, stakeholders and CI/CD pipelines require accessible, interactive visual dashboards to interpret complex multi-scanner benchmarks, depth degradation, and technique coverage without manual spreadsheet assembly.

This feature adds `tools/generate_dashboard.py`, a zero-dependency CLI tool that synthesizes evaluation metrics, depth recall breakdowns, code flow fidelity, and MITRE ATT&CK / ATLAS technique mappings into a standalone, self-contained, interactive HTML dashboard.

---

## 2. Requirements & User Stories

### User Story 1: Single & Multi-Scanner Visual Comparison (Core)
As a security researcher or engineer evaluating SAST tools:
I want to run `python tools/generate_dashboard.py --gold corpus/<lang>/gold.sarif.json --scanner "ScannerA=path/to/a.sarif" "ScannerB=path/to/b.sarif" --output dashboard.html`
So that I can open a rich, interactive HTML dashboard in any browser with zero network access required (air-gapped CI/CD compatible) and immediately inspect Precision, Recall, F1-Score, False Positive breakdowns, and comparative rankings.

### User Story 2: Depth Degradation & Flow Fidelity Visualizer
As an architect analyzing interprocedural taint propagation:
I want the dashboard to visually display recall across Single-Function, Interprocedural, and Cross-File boundaries alongside CodeFlow endpoint accuracy,
So that I can instantly see where scanners drop coverage as call-depth and file boundaries increase.

### User Story 3: CWE Class & Threat Matrix Heatmap
As a compliance and AppSec lead:
I want a matrix view mapping each CWE Top 25 weakness to its detection status and corresponding MITRE ATT&CK / ATLAS adversarial technique IDs,
So that I can identify blind spots across threat categories.

---

## 3. Non-Functional Requirements & Invariants

1. **Zero External Dependencies**: Must run on standard library Python 3 with no npm, pip, or CDN dependencies (`font`, `cdn.js`, etc.). All CSS, SVG charts, and interactive vanilla JS must be inlined.
2. **Constitution Principle I & II**: Dashboard must source numbers exclusively from the evaluation engine without modifying, post-processing, or skewing metrics.
3. **Constitution Principle III**: CLI-first with machine-readable exit codes, stdout progress, and documented CLI flags.
4. **Air-Gapped & Offline Ready**: Opening the HTML locally via `file://` must render 100% functional charts, tables, and filters.
