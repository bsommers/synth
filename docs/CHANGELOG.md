# Changelog

All notable changes to the **Synth** synthetic vulnerability corpus and SARIF evaluation harness will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- **Subphase 1.2**: PHP 8.x Modern Web Corpus (`corpus/php/`) covering 17 CWE classes with PDO parameterization and superglobal taint tracking (`specs/017-php-corpus`).
- **Subphase 1.3**: Solidity Smart Contract Corpus (`corpus/solidity/`) covering 10 smart contract weaknesses including Reentrancy, Unchecked Calls, and OpenZeppelin Guard discipline (`specs/018-solidity-corpus`).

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
