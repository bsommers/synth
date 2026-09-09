# Feature Specification: JavaScript Synthetic Vulnerability Corpus

**Feature Branch**: `009-javascript-corpus`

**Created**: 2026-09-08

**Status**: Draft

**Input**: User description: "Add a JavaScript vulnerability corpus as the eighth language in the rollout (specs/001-java-go-python-corpus, specs/002-rust-corpus, specs/003-zig-corpus, specs/004-c-corpus, specs/008-cpp-corpus), per the constitution's Corpus Scope & Language Rollout rule — Java, Go, Python, Rust, Zig, C, and C++ are all complete. Cover the same CWE Top 25 taxonomy discipline for JavaScript's dynamic runtime environment: 17 applicable classes (omitting memory safety classes CWE-787, CWE-125, CWE-416, CWE-476, CWE-190, and multi-thread race condition CWE-362, identical to Python's taxonomy boundary). Emphasize web and Node.js vulnerability shapes: DOM/Reflected XSS (CWE-079), SQL Injection (CWE-089), OS Command Injection (CWE-078), Code Injection / Eval (CWE-094), Prototype Pollution & Deserialization (CWE-502), Path Traversal (CWE-022), SSRF (CWE-918), and File Upload (CWE-434). Establish JavaScript's distinct false-positive discipline axis: Object Prototype & Safe Dynamic Property Discipline — distinguishing sound dynamic property access and safe prototype usage (`Object.create(null)`, `Map`, key allowlisting) from unconstrained prototype pollution vulnerabilities. Include single-function, interprocedural, and cross-file depth samples with `SOURCE:` markers to support flow-fidelity scoring."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - JavaScript Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

A security benchmarking practitioner needs a synthetic corpus of intentionally vulnerable JavaScript code covering every applicable class from the established CWE Top 25 taxonomy, paired with gold-standard SARIF findings — so JavaScript-capable static analysis tools (e.g. ESLint security plugins, Semgrep, CodeQL, Flowscope) can be evaluated with precision, recall, and F1 metrics under the identical standard applied to Java, Go, Python, Rust, Zig, C, and C++.

**Why this priority**: JavaScript is the ubiquitous language of web frontends and Node.js backend services. Establishing baseline parity allows immediate benchmarking of JS SAST tooling against the gold-standard harness.

**Independent Test**: Can be tested by generating `corpus/javascript/gold.sarif.json` from in-source `GOLD:` markers and running `tools/evaluate_scanner.py` using `corpus/javascript/gold.sarif.json` as both gold and scanner inputs, asserting precision = recall = 1.0, TP = total findings, FP = 0, FN = 0.

**Acceptance Scenarios**:

1. **Given** the JavaScript corpus files are authored, **When** `tools/generate_gold.py --language javascript` is run, **Then** it discovers all 17 applicable JavaScript classes and emits a valid SARIF v2.1.0 document (`corpus/javascript/gold.sarif.json`).
2. **Given** the generated `corpus/javascript/gold.sarif.json`, **When** `tools/evaluate_scanner.py` is executed with the gold file as both inputs, **Then** the comparator reports 100% precision and recall with zero false positives or false negatives.
3. **Given** each vulnerable variant in `corpus/javascript/cwe-*/`, **When** inspected, **Then** it contains exactly one `// GOLD: CWE-XXX` comment on the line immediately preceding the vulnerable sink statement.
4. **Given** each negative sample in `corpus/javascript/cwe-*/`, **When** inspected, **Then** it contains zero `GOLD:` and zero `SOURCE:` markers and implements safe, idiomatic behavior.

---

### User Story 2 - Dynamic Language & Web Injection Vectors (Priority: P1)

A security researcher needs JavaScript samples covering the core dynamic web vulnerability classes: Cross-Site Scripting (CWE-079), SQL Injection (CWE-089), OS Command Injection (CWE-078), Code Injection (CWE-094), Insecure Deserialization / Prototype Pollution (CWE-502), Path Traversal (CWE-022), SSRF (CWE-918), and Unrestricted File Upload (CWE-434).

**Why this priority**: Injection and dynamic evaluation vulnerabilities dominate real-world Node.js and browser security advisories.

**Independent Test**: Verified by matching SARIF sink locations on dangerous functions (`child_process.exec`, `eval`, `vm.runInNewContext`, `node-serialize.unserialize`, `db.query`, `fs.readFile`, `http.get`).

**Acceptance Scenarios**:

1. **Given** a JS sample executing unescaped shell commands via `child_process.exec`, **Then** a CWE-078 finding is recorded at the execution sink.
2. **Given** a JS sample executing untrusted code via `eval()` or `Function()`, **Then** a CWE-094 finding is recorded at the evaluation sink.
3. **Given** a JS sample interpolating untrusted input into SQL queries or HTML output, **Then** CWE-089 / CWE-079 findings are recorded at the sink statements.
4. **Given** a JS sample parsing untrusted serialized payloads or merging unbounded recursive objects into `Object.prototype`, **Then** a CWE-502 finding is recorded.

---

### User Story 3 - Prototype Pollution & Dynamic Access False-Positive Discipline (Priority: P2)

A SAST evaluator needs negative samples in JavaScript where dynamic property assignment or object merging is performed soundly (using `Object.create(null)`, `Map`, key allowlists, or defensive `hasOwnProperty` checks) — to measure whether scanners distinguish sound dynamic property manipulation from genuine prototype pollution vulnerabilities.

**Why this priority**: Syntactic scanners frequently flag `obj[key] = val` or `Object.assign()` indiscriminately. This discipline layer ensures scanners are penalized for naive pattern matching.

**Independent Test**: Asserted via a dedicated contract test (`tests/contract/test_js_prototype_discipline.py`) verifying that prototype-discipline negative samples remain sound and have no gold findings.

**Acceptance Scenarios**:

1. **Given** a prototype-discipline negative sample, **When** analyzed, **Then** object property writes operate on prototype-less objects (`Object.create(null)`) or validate keys against `__proto__` / `constructor`.
2. **Given** a naive scanner that flags all dynamic property access, **When** evaluated against the JavaScript corpus, **Then** it incurs false positive penalties on the negative samples.

---

### User Story 4 - Interprocedural & Cross-Module Depth Coverage with Flow Fidelity (Priority: P2)

A benchmark user needs depth samples in JavaScript spanning function boundaries (`vuln_interproc_1.js`, `negative_interproc_1.js`) and module import boundaries (`vuln_crossfile_1/`, `negative_crossfile_1/`) with `SOURCE: CWE-XXX` markers, enabling evaluation via `tools/recall_by_shape.py` and `tools/score_codeflows.py`.

**Why this priority**: Aligns JavaScript with Features 005, 006, and 007, ensuring JS depth samples support both sample-shape recall degradation analysis and SARIF `codeFlows` flow-fidelity scoring.

**Independent Test**: Run `tools/score_codeflows.py` against `corpus/javascript/gold.sarif.json` and verify `flow_matched == eligible` across all depth samples.

**Acceptance Scenarios**:

1. **Given** a JavaScript interprocedural depth sample, **When** inspected, **Then** it contains exactly 1 `// SOURCE: CWE-XXX` marker at the input entrypoint and 1 `// GOLD: CWE-XXX` marker at the sink in the same file.
2. **Given** a JavaScript cross-file depth sample group, **When** inspected, **Then** `// SOURCE: CWE-XXX` is placed in the entry module (`handler.js`) and `// GOLD: CWE-XXX` is placed in the sink module (`sink.js` / `database.js`).
3. **Given** `tools/score_codeflows.py --gold corpus/javascript/gold.sarif.json --scanner corpus/javascript/gold.sarif.json`, **Then** it reports 100% flow fidelity with zero wrong sources and zero missing flows.

---

### User Story 5 - Tooling Integration & Regression Protection (Priority: P1)

A developer maintaining the test suite needs automated contract and self-consistency tests for JavaScript, ensuring deterministic gold generation, marker line-number accuracy, and continuous integration gating.

**Why this priority**: Prevents regressions and maintains repo integrity across all 8 languages.

**Independent Test**: Execute `python -m pytest tests/` and verify all tests pass.

**Acceptance Scenarios**:

1. **Given** `tools/generate_gold.py --language javascript`, **When** executed multiple times, **Then** it outputs byte-identical `corpus/javascript/gold.sarif.json`.
2. **Given** `tests/contract/test_corpus_self_consistency.py`, **When** run with JavaScript included, **Then** all self-consistency checks pass.
3. **Given** `.github/workflows/ci.yml`, **When** executed on pull request, **Then** it validates `javascript` alongside all existing languages.

---

## Success Criteria

1. **SC-001 (Language Parity)**: All 17 applicable CWE Top 25 classes are represented in `corpus/javascript/cwe-*/`.
2. **SC-002 (Exact Finding Counts)**: Exactly 3 vulnerable variants for CWE-079, CWE-089, CWE-078; exactly 2 vulnerable variants for the remaining 14 classes; exactly 9 interprocedural depth variants; exactly 4 cross-file depth groups. Total gold findings = **50**.
3. **SC-003 (Deterministic SARIF)**: `tools/generate_gold.py --language javascript` produces a valid SARIF v2.1.0 document matching pinned SHA-256 ground truth.
4. **SC-004 (Depth & Flow Fidelity)**: All 13 flow-bearing JavaScript depth samples emit valid SARIF `codeFlows` matching 100% flow fidelity.
5. **SC-005 (Self-Consistency & Tests)**: All contract and unit tests pass with zero failures (`pytest tests/`).
