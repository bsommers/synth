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

## 7. Feature 015: Automated CI Benchmark Matrix & Badges (✅ Complete - 2026-09-10)
* **Goal**: Continuous SAST benchmark automation, static site packaging, and metric badge publishing.
* **Deliverables**:
  - Pure Python stdlib badge generator in `tools/generate_badges.py` producing SVG badges and Shields.io JSON endpoints for corpus statistics and scanner metrics ($P$, $R$, $F_1$, Depth Resilience).
  - Static site packaging script in `scripts/build_site.sh` bundling multi-language dashboards (`index.html`, `dashboard_*.html`) and badges.
  - Dedicated GitHub Actions benchmark and deployment workflow in `.github/workflows/benchmark.yml` with `workflow_dispatch` manual trigger and GitHub Pages deployment.
  - Comprehensive unit test coverage in `tests/unit/test_generate_badges.py` and `tests/unit/test_build_site.py`.

---

## 8. Feature 016: TypeScript Synthetic Vulnerability Corpus (✅ Complete - 2026-09-10)
* **Goal**: Expand Synth to TypeScript and strict typed modern runtimes (`corpus/typescript/`).
* **Deliverables**:
  - 17 applicable CWE Top 25 classes (50 deterministic gold SARIF findings).
  - Type-guard and branded nominal validation false-positive discipline axis (`tests/contract/test_ts_type_guard_discipline.py`).
  - Inter-procedural and cross-file depth samples with 100% SARIF `codeFlows` graph fidelity.

---

## 9. Feature 017: PHP 8.x Modern Web Corpus (✅ Complete - 2026-09-10)
* **Goal**: Expand Synth to modern PHP 8.x web ecosystems (`corpus/php/`).
* **Deliverables**:
  - 17 applicable CWE classes (50 deterministic gold SARIF findings).
  - Defensive discipline axis (`tests/contract/test_php_discipline.py`) testing PDO parameterization, `escapeshellarg`, `htmlspecialchars`, and safe JSON parsing.
  - Complete single-function, interprocedural, and cross-file depth coverage.

---

## 10. Feature 018: Solidity Smart Contract Corpus (✅ Complete - 2026-09-10)
* **Goal**: Expand Synth into Web3 and smart contract security (`corpus/solidity/`).
* **Deliverables**:
  - 10 smart contract vulnerability classes (32 gold findings) covering Reentrancy (SWC-107), Unchecked Calls (SWC-104), Integer Overflows (CWE-190), Missing Authorization (CWE-862), and `tx.origin` authentication (CWE-287).
  - OpenZeppelin `ReentrancyGuard`, `Ownable`, and `SafeERC20` discipline axis (`tests/contract/test_solidity_discipline.py`).

---

## 11. Feature 019: Asynchronous & Event-Loop Depth Suites (✅ Complete - 2026-09-11)
* **Goal**: Dedicated async flow benchmark evaluating SAST taint engines across coroutines, promises, channels, and worker pools.
* **Deliverables**:
  - 4 async corpora: `corpus/async-python/`, `corpus/async-javascript/`, `corpus/async-go/`, and `corpus/async-csharp/` (35 gold findings each, 140 total findings, 100% CodeFlow fidelity).
  - Contract testing across all 4 async suites (`tests/contract/test_async_*_self_consistency.py`).
  - Technical whitepaper: `docs/ASYNC_EVENT_LOOP_TAINT_TRACKING.md`.

---

## 12. Feature 020: AI Agent Security & Evaluation Tooling (✅ Complete - 2026-09-11)
* **Goal**: Advanced tooling for benchmarking AI code scanners and autonomous security agents without data contamination.
* **Deliverables**:
  - Comment-stripped and line-preserving blinded corpus exporter (`tools/export_blinded.py`).
  - Multi-trial driver with Canary leakage checks, variance, and pass@k scoring (`tools/run_agent_benchmark.py`).
  - Heterogeneous LLM output (Markdown table/JSON/text) to SARIF v2.1.0 adapter (`tools/adapt_agent_output.py`).
  - Automated AI code patch fix-quality evaluator (`tools/score_fix_quality.py`).
  - Rasch 1-PL Item Response Theory (IRT) difficulty calibration and Infit/Outfit MNSQ modeling (`tools/irt_calibration.py`).

---

## 13. Feature 021: Companion Threat Suites & Empirical Rigor (✅ Complete - 2026-09-11)
* **Goal**: Extend synthetic corpus into modern threat surfaces and enhance empirical evaluation rigor.
* **Deliverables**:
  - 5 companion threat suites: Prompt-Injection (`corpus/prompt-injection/`), Adversarial Distraction (`corpus/adversarial/`), Stored Injection (`corpus/stored-injection/`), Crypto/JWT/SSRF (`corpus/crypto-jwt-ssrf/`), and IaC Supply Chain (`corpus/iac-supply-chain/`).
  - Runnable multi-file benchmark application (`apps/runnable_app/`) with live E2E DAST testing (`tests/dast/test_e2e_dast.py`).
  - 4-Tier Match & False Positive taxonomy in `tools/evaluate_scanner.py`.
  - Cluster-adjusted sample sizing ($N_{eff} = N / D_{eff}$) and statistical power calculations in `tools/stats.py`.
  - Pre-registered declared capabilities matrix (`mappings/declared_capabilities.json`).
  - Scientific governance and holdout rotation policy (`docs/BENCHMARK_GOVERNANCE.md`).

---

## 14. Feature 022: Tier 2 Modern Weaknesses Expansion (Phase 2) (✅ Complete - 2026-10-27)
* **Goal**: Expand Synth into Tier 2 modern weaknesses ("On-The-Cusp" and high-impact web flaws) across polyglot languages, deep interprocedural/cross-file control flows, and hardened false-positive defenses.
* **Deliverables**:
  - **Subphase 2.1 & 2.2**: Polyglot & Depth Expansion of Cryptographic Misuse, JWT & SSRF Bypass (`corpus/crypto-jwt-ssrf/`):
    - Expanded from pilot prototype to 6 weakness classes (`CWE-327` Broken Crypto, `CWE-328` Weak Hash, `CWE-338` Weak PRNG, `CWE-347` JWT Validation, `CWE-798` Hardcoded Secrets, `CWE-918` SSRF Bypass).
    - 36 sample files, 19 gold findings (7 depth findings with SARIF `codeFlows`), polyglot across Python, Go, JavaScript, Java, and C#.
    - Verified by `tests/contract/test_crypto_jwt_ssrf_corpus.py` and documented in `docs/CRYPTO_JWT_SSRF_SUITE.md`.
  - **Subphase 2.3**: Concurrency, Race Conditions & TOCTOU Companion Suite (`corpus/concurrency-toctou/`):
    - 3 weakness classes: `cwe-367-toctou-filesystem`, `cwe-362-shared-state-race`, and `cwe-362-async-task-race`.
    - 22 sample files, 10 gold findings (4 depth findings with SARIF `codeFlows`), polyglot across Python, C, C++, Go, and Java.
    - Verified by `tests/contract/test_concurrency_toctou_corpus.py` and documented in `docs/CONCURRENCY_TOCTOU_SUITE.md`.
  - **Subphase 2.4**: XML External Entity (XXE) & Deserialization Companion Suite (`corpus/xxe-deserialization/`):
    - 3 weakness classes: `cwe-611-xxe-injection`, `cwe-776-xml-entity-expansion` (Billion Laughs), and `cwe-502-unsafe-deserialization`.
    - 26 sample files, 11 gold findings (5 depth findings with SARIF `codeFlows`), polyglot across Python, Java, C#, and PHP.
    - Verified by `tests/contract/test_xxe_deserialization_corpus.py` and documented in `docs/XXE_DESERIALIZATION_SUITE.md`.
  - **Taxonomy & Technique Mappings**: Added CWE-328, CWE-338, CWE-367, CWE-776, CWE-502, CWE-611, CWE-362, CWE-798, and CWE-918 to `corpus/TAXONOMY.md` and mapped to MITRE ATT&CK techniques in `corpus/TECHNIQUE_MAPPING.md`.
  - **Test Suite Expansion**: Total tests expanded to 557 passing tests with full self-consistency, deterministic gold generation, and depth sink discipline contracts.

## 15. Feature 023: Flawed vs Flawless Sanitizer Bypass Matrix (Phase 3.2) (✅ Complete - 2026-10-28)
* **Goal**: Measure whether scanners wrongly trust subtly broken sanitizers (false-negative passes) while still crediting robust ones.
* **Deliverables**:
  - Companion suite `corpus/sanitizer-bypass/` with 3 weakness classes: `cwe-022-single-pass-path-strip` (`replace("../", "")` bypassed by `....//`), `cwe-601-unanchored-redirect-regex` (`^https://example.com` bypassed by `example.com.evil.test`), and `cwe-079-incomplete-xss-blacklist` (`<script>`-only stripping).
  - Each class has 4 bypassable variants (`vuln_variant_1..4`: Python, JavaScript, Java, Go), 4 robust negatives (`negative_1..4`) and a Python interprocedural pair; 30 sample files, 15 gold findings (3 depth findings with SARIF `codeFlows`).
  - `tools/generate_gold.py` gained a per-suite variant override (`SUITE_VARIANT_COUNTS = {"sanitizer-bypass": 4}`) so this suite requires 4 variants per class instead of 2.
  - CWE-601 mapped to ATT&CK `T1566.002`; technique-mapping validator now checks 36 classes.
  - Verified by `tests/contract/test_sanitizer_bypass_corpus.py` (suite total: 566 tests) and documented in `docs/SANITIZER_BYPASS_SUITE.md`.
  - Open: scanner benchmarking against the suite (`SANBYPASS-003`, see `docs/EXPANSION_PLAN.md`).



