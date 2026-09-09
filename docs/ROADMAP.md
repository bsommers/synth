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

## 5. Feature 013: C# / .NET Synthetic Vulnerability Corpus (Active)
* **Goal**: Expand Synth to the C# and modern .NET ecosystem (`corpus/csharp/`).
* **Key Vulnerability & Discipline Vectors**:
  - Comprehensive CWE Top 25 coverage adapted to .NET runtime semantics: SQL/LINQ injection (`CWE-089`), Command Injection (`CWE-078`), Path Traversal (`CWE-022`), SSRF (`CWE-918`), Insecure Deserialization (`CWE-502`), Hardcoded Credentials (`CWE-798`), Cryptographic Weaknesses (`CWE-327`), and Memory Corruption in `unsafe` contexts (`CWE-787`, `CWE-125`).
  - **Language-Specific Discipline Axis**: .NET Safe Construction & Unsafe Pointer Discipline — distinguishing safe managed `Span<T>`/`ReadOnlySpan<T>` and parameterized LINQ/EF Core queries from raw pointer manipulation and unparameterized raw SQL (`FromSqlRaw`).
  - Multi-layer depth shapes: Single-Function, Interprocedural async/await methods, and Cross-File namespace/class imports.
  - Deterministic gold SARIF generation and contract testing.

---

## 6. Feature 014: Automated CI Benchmark Matrix & Badges (Planned)
* **Goal**: Continuous SAST benchmark execution in GitHub Actions, maintaining up-to-date performance dashboards and PR scoring badges.
* **Key Components**:
  - Scheduled nightly scanner runs (CodeQL, Semgrep, Bandit, Gosec, Flowscope).
  - Automated deployment of benchmark dashboards to GitHub Pages.
  - Markdown badge generator for repository READMEs (Precision, Recall, F1, Depth Resilience).
