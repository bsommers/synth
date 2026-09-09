# Synth Strategic Roadmap

This document outlines the planned future evolutionary phases for Synth, expanding corpus diversity, framework modeling, sanitizer evaluation, and reporting.

---

## 1. Feature 009: JavaScript & TypeScript Synthetic Vulnerability Corpus (Active)
* **Goal**: Expand Synth to the JavaScript and TypeScript ecosystem (`corpus/javascript/`, `corpus/typescript/`).
* **Key Vulnerability & Discipline Vectors**:
  - Full CWE Top 25 coverage for dynamic language vectors (DOM XSS `CWE-079`, Prototype Pollution `CWE-1321` / `CWE-094`, SSRF `CWE-918`, Command Injection `CWE-078`, Path Traversal `CWE-022`, Insecure Deserialization `CWE-502`).
  - **Language-Specific Discipline Axis**: Type assertion discipline / Prototype mutation boundary negatives (testing cheap heuristics that flag all object mutations or prototype accesses).
  - Multi-layer depth shapes: Single-Function, Interprocedural Promise/Callback chains (`vuln_interproc_1.js`), and Cross-Module ES/CommonJS imports (`vuln_crossfile_1/`).
  - Deterministic gold SARIF generation and contract testing.

---

## 2. Feature 010: Framework-Annotated Corpus Mirrors (Web Framework Entrypoints)
* **Goal**: Provide companion framework-annotated mirrors (`corpus/python-flask/`, `corpus/java-spring/`, `corpus/go-gin/`, `corpus/javascript-express/`) to benchmark enterprise SAST/DAST engines (e.g. GitHub CodeQL, Snyk, Semgrep Pro) in their native web-entrypoint configurations.
* **Key Components**:
  - Annotates sources with framework route decorators (`@app.route`, `@GetMapping`, `router.get`) to activate `RemoteFlowSource` taint engines.
  - Compares raw standalone function recall vs framework-annotated recall to measure scanner reliance on framework harnesses.

---

## 3. Feature 011: Advanced Sanitizer & Defensive Guard Matrix
* **Goal**: Systematically evaluate scanner false-positive resistance against modern defensive coding idioms.
* **Key Components**:
  - Matrix of defensive styles: Regex allowlists, type coercions (`int()`, `Number()`), cryptographic hashing, path canonicalization, allowlist dictionaries, and early-exit branching guards.
  - Evaluates whether scanners track state sanitization or blindly alert at danger sinks.

---

## 4. Feature 012: Interactive HTML Benchmark Dashboard Generator
* **Goal**: Provide a lightweight, zero-dependency CLI command (`python tools/generate_dashboard.py`) to turn SARIF evaluations into interactive HTML dashboards.
* **Key Components**:
  - Precision-Recall tradeoff curves across all evaluated scanners.
  - Interactive depth-degradation charts (Single-Function vs Interprocedural vs Cross-File).
  - MITRE ATT&CK and ATLAS adversarial technique heatmaps.
