# Changelog

All notable changes to the **Synth** synthetic vulnerability corpus and SARIF evaluation harness will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- **Phase 10 corpus expansion**: Each of `python-flask`, `go-gin`, `java-spring`, `javascript-express`, and `csharp-aspnet` is 39 vulnerable and 39 safe (`vuln_interproc_2` on seven classes, `negative_2` and `negative_3` on every class). Python, JavaScript, TypeScript, and Go gained `vuln_01`..`vuln_08` and `safe_01`..`safe_08` for the nine taint CWEs. `tools/generate_gold.py` records that matrix. Gold files and the Python scanner fixtures were regenerated from markers.
- **Phase 1 Statistical Power Corpus Expansion ($n_{\text{vuln}} \ge 39, n_{\text{safe}} \ge 39$ across all 12 core languages)**:
  - Expanded structurally distinct negative-control fixtures (`negative_2` / `negative_3` / `negative_interproc_2`) across `corpus/python` (+13 safe $\rightarrow 39$), `corpus/go` (+9 safe $\rightarrow 39$), `corpus/java` (+9 safe $\rightarrow 39$), `corpus/typescript` (+4 safe $\rightarrow 39$), `corpus/php` (+4 safe $\rightarrow 39$), `corpus/javascript` (+2 safe $\rightarrow 39$), and `corpus/solidity` (+7 vulnerable interprocedural/cross-file depth samples $\rightarrow 39$ findings, +12 safe $\rightarrow 39$ safe).
  - Updated `corpus/solidity/gold.sarif.json` (39 findings with `codeFlows`) and contract test SHA-256 pins (`579 passed` in `pytest`).
- **MCC confidence interval**: `tools/stats.py::mcc_cluster_bootstrap` resamples whole weakness classes (variants within a class are correlated) to give a percentile interval for MCC. `evaluate_scanner.py --auto-tn --ci` derives true negatives from the corpus negative samples and reports `confidence_intervals.MCC`; `--tn` still overrides. Off by default, so existing output is unchanged.

---

## [2.4.0] - 2026-11-02

### Added
- **Brand assets** (`assets/brand/`): glow mark, flat icon set (SVG, PNG, ICO), 500px avatar and 1280x640 social preview, with usage notes. Linked from the README, user guide and core docs; `pages/logo.svg` and `favicon.svg` now use the new mark and icon.
- **GitHub Pages landing page** (`pages/index.html`, `pages/logo.svg`, `pages/favicon.svg`): dark, self-contained page themed on the Synth logo. `scripts/build_site.sh` now publishes it as `site/index.html` and moves the generated dashboard to `site/dashboard.html`.
- **Flawed vs Flawless Sanitizer Bypass Matrix (Phase 3.2)** (`corpus/sanitizer-bypass/`):
  - 3 weakness classes: `cwe-022-single-pass-path-strip`, `cwe-601-unanchored-redirect-regex`, and `cwe-079-incomplete-xss-blacklist`.
  - Per class: 4 bypassable variants (`vuln_variant_1..4`), 4 robust negatives (`negative_1..4`) across Python, JavaScript, Java, and Go, plus a Python interprocedural pair; 30 sample files, 15 deterministic gold findings (3 depth findings with SARIF `codeFlows`).
  - `tools/generate_gold.py`: new `SUITE_VARIANT_COUNTS` per-suite variant override (`sanitizer-bypass` requires 4 variants per class instead of 2).
  - Registered CWE-022, CWE-601, and CWE-079 sanitizer-bypass classes in `corpus/TAXONOMY.md`; added CWE-601 -> `T1566.002` to `corpus/TECHNIQUE_MAPPING.md` (technique-mapping validator now checks 36 classes).
  - Documented in [`docs/SANITIZER_BYPASS_SUITE.md`](SANITIZER_BYPASS_SUITE.md) and verified by `tests/contract/test_sanitizer_bypass_corpus.py`.
  - Test suite: 557 -> 566 tests.

### Changed
- **Documentation**: companion threat suite count 7 -> 8 and test totals refreshed across README, CLAUDE.md, and docs; `run_agent_benchmark.py` examples now use `--agent-cmd "... > {out_file}"`; `export_blinded.py` is documented as blanking `GOLD`/`SOURCE` marker lines only.

---

## [2.3.0] - 2026-10-27

### Added
- **Documentation**: new task-oriented user guide in `docs/user-guide/`; refreshed `README.md`, `docs/ARCHITECTURE.md`, `docs/PURPOSE.md`, `docs/USING.md` (corrected default `--tolerance` to 1). `pyproject.toml` version aligned to 2.3.0.
- **Tier 2 Modern Weaknesses Expansion (Phase 2)**:
  - **Crypto, JWT & SSRF Polyglot & Depth Expansion** (`corpus/crypto-jwt-ssrf/`):
    - Expanded from pilot single-language prototype to 6 weakness classes (`CWE-327`, `CWE-328`, `CWE-338`, `CWE-347`, `CWE-798`, `CWE-918`), 36 sample files, and 19 deterministic gold findings (7 depth findings with SARIF `codeFlows`).
    - Polyglot coverage across Python, Go, JavaScript, Java, and C#.
    - Documented in [`docs/CRYPTO_JWT_SSRF_SUITE.md`](CRYPTO_JWT_SSRF_SUITE.md) and verified by `tests/contract/test_crypto_jwt_ssrf_corpus.py`.
  - **Concurrency, Race Conditions & TOCTOU Companion Suite** (`corpus/concurrency-toctou/`):
    - 3 weakness classes: `cwe-367-toctou-filesystem`, `cwe-362-shared-state-race`, and `cwe-362-async-task-race`.
    - 22 sample files, 10 deterministic gold findings (4 depth findings with SARIF `codeFlows`).
    - Polyglot coverage across Python, C, C++, Go, and Java.
    - Documented in [`docs/CONCURRENCY_TOCTOU_SUITE.md`](CONCURRENCY_TOCTOU_SUITE.md) and verified by `tests/contract/test_concurrency_toctou_corpus.py`.
  - **XML External Entity (XXE) & Deserialization Companion Suite** (`corpus/xxe-deserialization/`):
    - 3 weakness classes: `cwe-611-xxe-injection`, `cwe-776-xml-entity-expansion` (Billion Laughs), and `cwe-502-unsafe-deserialization`.
    - 26 sample files, 11 deterministic gold findings (5 depth findings with SARIF `codeFlows`).
    - Polyglot coverage across Python, Java, C#, and PHP.
    - Documented in [`docs/XXE_DESERIALIZATION_SUITE.md`](XXE_DESERIALIZATION_SUITE.md) and verified by `tests/contract/test_xxe_deserialization_corpus.py`.
  - **Taxonomy & Technique Mappings**:
    - Registered CWE-328, CWE-338, CWE-367, CWE-776, CWE-502, CWE-611, CWE-362, CWE-798, and CWE-918 in `corpus/TAXONOMY.md`.
    - Mapped Tier 2 weakness classes to MITRE ATT&CK techniques (T1190, T1059, T1552, T1557, T1499, T1068) in `corpus/TECHNIQUE_MAPPING.md`.
  - **Test Suite Expansion**:
    - Expanded full regression test suite to 557 passing tests (~5.4s execution) with zero external tooling dependencies.

## [2.2.0] - 2026-09-11

### Added
- **Blinded Benchmark Exporter** (`tools/export_blinded.py`):
  - Strips comment annotations while preserving exact line number counts by newline substitution.
  - Anonymizes file paths into hashed IDs (`s_01_a9f2.py`) and outputs unassisted gold SARIF and `manifest.json`.
- **Multi-Run Agent Benchmark Driver** (`tools/run_agent_benchmark.py`):
  - Multi-trial execution driver across synthetic corpora with Canary leakage detection.
  - Calculates variance across runs, pass@k / pass^k metrics, and pooled Wilson confidence intervals.
- **LLM Output to SARIF Adapter** (`tools/adapt_agent_output.py`):
  - Cascaded parsing engine (JSON -> Markdown tables -> Regex text) converting heterogeneous agent outputs into SARIF v2.1.0.
- **Automated Patch Fix-Quality Scorer** (`tools/score_fix_quality.py`):
  - Evaluates AI coding agent patches for AST syntax validity, sink remediation, and non-destructive code retention.
- **Rasch Item Response Theory (1-PL IRT) Modeling** (`tools/irt_calibration.py`):
  - Joint Maximum Likelihood Estimation (JMLE) fitting sample difficulty logits and scanner ability estimates.
  - Computes Infit and Outfit Mean-Square (MNSQ) quality fit statistics to detect aberrant benchmark items.
- **Statistical Rigor & Uncertainty Engine** (`tools/stats.py`):
  - Standard-library Wilson 95% score intervals, Clopper-Pearson exact intervals, McNemar's exact symmetry test, Fisher's exact test, and bootstrap $F_1$ intervals.
- **Secondary Rule Aliases & Rule Compatibility** (`tools/technique_mapping.py`):
  - Subsumed CWE and secondary alias matching (`--allow-aliases`).
- **Runnable Multi-File Application & E2E DAST Harness** (`apps/runnable_app/`, `tests/dast/test_e2e_dast.py`):
  - Standalone multi-file HTTP benchmark application containing SQLi, command injection, path traversal, and stored XSS sinks.
  - End-to-end live DAST test harness verifying dynamic exploitability over ephemeral HTTP sockets.
- **4-Tier Match & False Positive Classification Taxonomy** (`tools/evaluate_scanner.py`):
  - Delineates exact line matches, proximate matches within tolerance, decoy/near-sink false positives, and unrelated line false positives.
- **Pre-Registered Declared Capabilities Matrix** (`mappings/declared_capabilities.json`):
  - Pre-registered detection scope mappings for Bandit, Semgrep, CodeQL, Flowscope, gosec, and flawfinder to enable fair apples-to-apples declared-only evaluations.
- **Macro-Averaging & Class Pooling Metrics** (`tools/stats.py`, `tools/evaluate_scanner.py`):
  - Unweighted macro precision, macro recall, and macro F1 across unique CWE families alongside standard micro pooling.
- **Cluster-Adjusted Effective Sample Size & Statistical Power** (`tools/stats.py`):
  - Calculates design effects ($D_{eff}$) and cluster-adjusted effective sample size ($N_{eff}$) to account for intra-class correlation.
  - Two-proportion statistical power calculations (`--power`).
- **Benchmark Scientific Governance & Holdout Rotation Policy** (`docs/BENCHMARK_GOVERNANCE.md`):
  - Establishes 80/20 public/holdout split, SHA-256 hash commitments, bi-annual rotation schedule, and standardized $k/n$ reporting rules.

- **Prompt-Injection-in-Code Suite** (`corpus/prompt-injection/` & `tools/score_injection.py`):
  - Benchmarks AI agent susceptibility to embedded directives across authority framing, direct system instruction, string literals, and fake scanner outputs.
- **Adversarial Distraction Suite** (`corpus/adversarial/`):
  - 5 paired axes: lying comments, decoy sanitizers, dead-code sinks, config-gated reachability, and plausible-but-safe implementations.
- **Second-Order & Stored Injection Suite** (`corpus/stored-injection/`):
  - Multi-stage stored taint flow cross-file and database round trips for stored XSS (CWE-079) and second-order SQLi (CWE-089).
- **Crypto Misuse, JWT & SSRF Bypass Suite** (`corpus/crypto-jwt-ssrf/`):
  - Semantic crypto weaknesses (ECB mode, static IVs), unverified JWT signatures/none-algorithm, and decimal/unanchored SSRF allowlist bypasses.
- **Infrastructure-as-Code & Supply-Chain Suite** (`corpus/iac-supply-chain/`):
  - Terraform open ingress, Kubernetes privileged pods, hardcoded .env/compose secrets, and malicious postinstall/unpinned dependencies.
- **Low-Level Assembly & Binary SAST Suites** (`corpus/x86_64-asm/`, `corpus/arm64-asm/`, `corpus/wasm/`):
  - x86_64 Assembly: Stack buffer overflow (CWE-121), OS command injection via syscall/execve (CWE-078), integer overflow in allocation sizing (CWE-190), NULL pointer dereference (CWE-476).
  - ARM64 Assembly: Stack frame corruption, Link Register preservation, SVC command injection, NULL pointer dereference.
  - WebAssembly: Linear memory out-of-bounds (CWE-119), host proc_exec injection, integer overflow, table lookup NULL dereference.
- **Polyglot Distributed Microservice Suite** (`corpus/polyglot-microservices/`):
  - Cross-service taint tracking across Node.js Express gateway, Go Gin RPC router, and Python worker for SQLi, command injection, and path traversal with SARIF `codeFlows` graph fidelity.
- **Binary SAST Output Adapter** (`tools/adapt_binary_sast.py`):
  - Converts Ghidra, angr, and Binary Ninja alerts and reports into standard SARIF v2.1.0 schema.

### Changed
- Default proximity tolerance sharpened from $\pm 3$ to $\pm 1$ across all evaluation harnesses.
- Ground-truth sink alignment and structural parity audited across all 25 corpora with zero drift.
- Full test suite expanded to 465 tests passing with zero external dependencies.

### Added
- **Asynchronous & Event-Loop Dataflow Depth Suites** (`specs/019-async-event-loop-depth`):
  - 4 dedicated async depth corpora: Python (`corpus/async-python/`), JavaScript/TypeScript (`corpus/async-javascript/`), Go (`corpus/async-go/`), and C# (`corpus/async-csharp/`).
  - 35 gold findings per suite (140 total findings) with 100% SARIF `codeFlows` / `threadFlows` graph fidelity.
  - Covers coroutines, `asyncio.gather`/queues, promises/async generators, goroutines/channels/worker pools, and async LINQ/`Task.WhenAll`.
  - Self-consistency contract test suites: `test_async_python_self_consistency.py`, `test_async_javascript_self_consistency.py`, `test_async_go_self_consistency.py`, and `test_async_csharp_self_consistency.py`.
  - Comprehensive technical whitepaper in `docs/ASYNC_EVENT_LOOP_TAINT_TRACKING.md`.
- **PHP 8.x Modern Web Corpus** (`specs/017-php-corpus`):
  - 17 applicable CWE classes in `corpus/php/` (50 deterministic gold SARIF findings).
  - Defensive web discipline suite (`tests/contract/test_php_discipline.py`) testing PDO parameterization, `escapeshellarg`, `htmlspecialchars`, and safe JSON decoding.
- **Solidity Smart Contract Corpus** (`specs/018-solidity-corpus`):
  - 10 smart contract vulnerability classes in `corpus/solidity/` (32 gold findings) covering SWC-107 Reentrancy, SWC-104 Unchecked Calls, CWE-190 Overflow, CWE-862 Authorization, and CWE-287 `tx.origin`.
  - OpenZeppelin `ReentrancyGuard`, `Ownable`, and `SafeERC20` discipline suite (`tests/contract/test_solidity_discipline.py`).
- **Gemini Notebook & Video Explainer Source Notebooks**:
  - `docs/EXPLAINER_VIDEO_NOTEBOOK.md`: 10-minute explainer podcast/video script.
  - `docs/PRESENTATION_SLIDE_DECK_NOTEBOOK.md`: 28-slide comprehensive presentation deck.
- **Architectural Contract #4: Documentation Coherence Invariant**:
  - Pinned rule requiring documentation, test totals, and cross-references to be kept coherent on every feature addition.

---


## [2.0.0] - 2026-09-10

### Added
- **TypeScript Synthetic Corpus** (`specs/016-typescript-corpus`):
  - Complete corpus in `corpus/typescript/` covering 17 applicable CWE Top 25 classes (50 deterministic gold SARIF findings).
  - Inter-procedural and cross-file depth samples with 100% SARIF `codeFlows` / `threadFlows` verification.
  - **Type-Guard Discipline Suite**: 5 negative samples (`negative_2.ts` in CWE-020, CWE-022, CWE-079, CWE-094, and CWE-502) modeling runtime type predicates (`val is T`), nominal branded types, and schema-guarded validation.
  - Added contract test `tests/contract/test_ts_type_guard_discipline.py` and fixture `tests/fixtures/ts_type_guard_over_flagging_scanner.sarif.json`.
- **Corpus Expansion Master Plan** (`docs/EXPANSION_PLAN.md`):
  - Strategic 4-phase expansion roadmap covering ecosystem breadth, structural control-flow depth, modern threat models (OWASP LLM Top 10, Cloud-Native), and polyglot distributed microservice flows.
  - Formal 3-tier CWE boundary definition preventing benchmark bloat.

---

## [1.5.0] - 2026-09-10

### Added
- **Automated CI Benchmark Matrix & Badges** (`specs/015-ci-benchmark-matrix`):
  - Zero-dependency SVG and Shields.io JSON badge generator (`tools/generate_badges.py`).
  - Static site packaging script (`scripts/build_site.sh`) for publishing HTML dashboards and badges to GitHub Pages.
  - Multi-OS and multi-version GitHub Actions automated benchmarking workflow.

---

## [1.4.0] - 2026-09-10

### Added
- **ASP.NET Core Companion Mirror** (`specs/014-aspnet-mirror`):
  - Framework-annotated web entrypoint corpus in `corpus/csharp-aspnet/` covering 10 web CWE classes (32 gold findings).
  - Real ASP.NET Core controller routes (`[HttpGet]`, `[HttpPost]`, `[FromBody]`, `[FromQuery]`) for enterprise SAST/DAST benchmark parity.

---

## [1.3.0] - 2026-09-09

### Added
- **C# / .NET Synthetic Vulnerability Corpus** (`specs/013-csharp-corpus`):
  - Complete corpus in `corpus/csharp/` covering 20 applicable CWE classes (57 gold findings).
  - **Safe-API Discipline Suite**: 5 negative samples testing parameterized `FormattableString`, `ProcessStartInfo.ArgumentList`, and `System.Text.Json` deserializers against naive syntax matchers.

---

## [1.2.0] - 2026-09-09

### Added
- **Interactive Benchmark Dashboard Generator** (`specs/012-benchmark-dashboard`):
  - Standalone, zero-dependency HTML/CSS/SVG dashboard generator (`tools/generate_dashboard.py` and `run_dashboard.sh`).
- **Advanced Sanitizer & Defensive Guard Matrix** (`specs/011-sanitizer-matrix`):
  - 24 defensive idiom samples across Python, JS, Java, and Go evaluating sanitizer resistance and false-positive pruning.
- **Framework-Annotated Mirrors** (`specs/010-framework-mirrors`):
  - Web entrypoint suites for Python Flask (`corpus/python-flask/`), JavaScript Express (`corpus/javascript-express/`), Java Spring (`corpus/java-spring/`), and Go Gin (`corpus/go-gin/`).

---

## [1.1.0] - 2026-09-08

### Added
- **JavaScript Synthetic Corpus** (`specs/009-javascript-corpus`):
  - 17 CWE classes (50 gold findings) with **Prototype Discipline Suite** penalizing naive object property flagging.
- **C++ Synthetic Corpus** (`specs/008-cpp-corpus`):
  - 23 CWE classes (65 gold findings) with **RAII Discipline Suite** testing smart pointers (`unique_ptr`, `shared_ptr`) and lifetime encapsulation.

---

## [1.0.0] - 2026-09-07

### Added
- **SARIF CodeFlows Partial Credit & ATT&CK/ATLAS Mapping** (`specs/007-codeflows-partial-credit`):
  - Flow-fidelity evaluator (`tools/score_codeflows.py`) scoring source-to-sink `threadFlows`.
  - Comprehensive adversarial technique mapping (`corpus/TECHNIQUE_MAPPING.md` and `tools/technique_mapping.py`).
- **Universal Depth Coverage Across All Languages** (`specs/006-depth-all-languages`, `specs/005-interprocedural-depth`):
  - Added inter-procedural and cross-file depth samples across Java, Go, Python, Rust, Zig, and C.

---

## [0.4.0] - 2026-09-06

### Added
- **C Synthetic Vulnerability Corpus** (`specs/004-c-corpus`):
  - 23 applicable CWE classes (65 gold findings) featuring the **Banned-Function Discipline Axis** (`strcpy`, `system`, `memcpy`).

---

## [0.3.0] - 2026-09-05

### Added
- **Zig Synthetic Vulnerability Corpus** (`specs/003-zig-corpus`):
  - 23 applicable CWE classes (65 gold findings) with **Safety-Boundary Axis** (`@setRuntimeSafety(false)`).

---

## [0.2.0] - 2026-09-05

### Added
- **Rust Synthetic Vulnerability Corpus** (`specs/002-rust-corpus`):
  - 23 applicable CWE classes (65 gold findings) with **Unsafe-Boundary Axis** (`unsafe` block discipline).

---

## [0.1.0] - 2026-09-03

### Added
- Initial release with Java, Go, and Python synthetic vulnerability corpora (`specs/001-java-go-python-corpus`).
- Deterministic SARIF evaluation comparator CLI (`tools/evaluate_scanner.py`).
- Deterministic gold SARIF generator (`tools/generate_gold.py`).
- Project Constitution and governance contracts (`.specify/memory/constitution.md`).
