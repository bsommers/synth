# Synth Strategic Roadmap

This document outlines the planned future evolutionary phases for Synth, expanding corpus diversity, framework modeling, sanitizer evaluation, and reporting.

---

## 1. Feature 009: JavaScript Synthetic Vulnerability Corpus (✅ Complete - 2026-09-08)
* **Goal**: Expand Synth to the JavaScript and Node.js ecosystem (`corpus/javascript/`).
* **Deliverables**:
  - Full CWE Top 25 coverage for dynamic language vectors across 17 applicable classes (50 gold findings).
  - Object prototype & dynamic property false-positive discipline axis (`tests/contract/test_js_prototype_discipline.py`).
  - Multi-layer depth shapes: Single-Function, Interprocedural Promise/Callback chains (`vuln_interproc_1.js`), and Cross-Module ES/CommonJS imports (`vuln_crossfile_1/`).
  - Deterministic gold SARIF generation and regression testing.

---

## 2. Feature 010: Framework-Annotated Corpus Mirrors (✅ Complete - 2026-09-09)
* **Goal**: Companion framework-annotated mirrors (`corpus/python-flask/`, `corpus/java-spring/`, `corpus/go-gin/`, `corpus/javascript-express/`) for benchmarking enterprise SAST/DAST engines (e.g. GitHub CodeQL, Snyk, Semgrep Pro) in their native web-entrypoint configurations.
* **Deliverables**:
  - 4 companion mirrors across 10 web CWE classes (128 total gold findings).
  - Annotates sources with framework route decorators (`@app.route`, `@GetMapping`, `router.get`) activating `RemoteFlowSource` taint rules.
  - Contract testing in `tests/contract/test_framework_mirrors.py`.

---

## 3. Feature 011: Advanced Sanitizer & Defensive Guard Matrix (✅ Complete - 2026-09-09)
* **Goal**: Systematically evaluate scanner false-positive resistance against modern defensive coding idioms.
* **Deliverables**:
  - 24 defensive guard samples across Python, JavaScript, Java, and Go in `corpus/sanitizers/`.
  - Zero-vulnerability contract verification in `tests/contract/test_sanitizer_matrix.py`.
  - Evaluation CLI in `tools/evaluate_sanitizers.py` calculating sanitizer resistance and attributable FP rates.

---

## 4. Feature 012: Interactive HTML Benchmark Dashboard Generator (✅ Complete - 2026-09-09)
* **Goal**: Turn benchmark evaluations into self-contained, interactive HTML dashboards with zero external runtime dependencies.
* **Deliverables**:
  - Pure Python stdlib generator in `tools/generate_dashboard.py` with embedded CSS/SVG/JS charts.
  - Multi-scanner precision-recall tradeoff cards and depth-degradation charts.
  - Interactive CWE heatmaps and MITRE ATT&CK / ATLAS coverage tables.
  - Turnkey runner script in `run_dashboard.sh`.

---

## 5. Feature 013: C# / .NET Synthetic Vulnerability Corpus (✅ Complete - 2026-09-09)
* **Goal**: Expand Synth to the C# and modern .NET ecosystem (`corpus/csharp/`).
* **Deliverables**:
  - Full CWE Top 25 coverage adapted to .NET runtime semantics across 20 applicable classes (57 gold findings).
  - Safe API & Parameterization false-positive discipline axis (`tests/contract/test_csharp_discipline.py`) testing SQL parameterization, safe process invocation, path root validation, type-safe JSON deserialization, and regex timeouts.
  - Multi-layer depth shapes: 10 interprocedural flow pairs (`vuln_interproc_1.cs`) and 4 cross-file multi-class groups (`vuln_crossfile_1/`) with 100% flow fidelity.
  - Pinned gold standard SARIF generation (`corpus/csharp/gold.sarif.json`) and self-consistency contracts.

---

## 6. Feature 014: ASP.NET Core Companion Mirror (✅ Complete - 2026-09-10)
* **Goal**: Extend the Feature 010 framework-mirror pattern to C# / ASP.NET Core (`corpus/csharp-aspnet/`), reusing `corpus/csharp/`'s vulnerable/safe idioms wrapped in `[ApiController]`/`[HttpGet]`/`[HttpPost]` conventions.
* **Deliverables**:
  - 10 web/flow-bearing CWE classes (identical set to the other 4 mirrors), 32 gold findings.
  - `[ApiController]` required-annotation contract, verified by `tests/contract/test_framework_mirrors.py`.
  - Single-function and interprocedural depth shapes (no cross-file, matching the other mirrors); CWE-352 (CSRF) uses the real `[ValidateAntiForgeryToken]` attribute as its safe control.

## 7. Feature 015: Automated CI Benchmark Matrix & Badges (Planned)
* **Goal**: Continuous SAST benchmark execution in GitHub Actions, maintaining up-to-date performance dashboards and PR scoring badges.
* **Key Components**:
  - Scheduled nightly scanner runs (CodeQL, Semgrep, Bandit, Gosec). Flowscope is excluded from this rotation until its current rule-loading regression (a Phase 10 rule pack violates a hardcoded Phase 1 CWE scope check — it currently fails on every input, not just this corpus) is fixed upstream.
  - Automated deployment of benchmark dashboards to GitHub Pages.
  - Markdown badge generator for repository READMEs (Precision, Recall, F1, Depth Resilience).
