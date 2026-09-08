# Feature Specification: C++ Synthetic Vulnerability Corpus

**Feature Branch**: `008-cpp-corpus`

**Created**: 2026-09-08

**Status**: Draft

**Input**: User description: "Add a C++ vulnerability corpus as the seventh language in the rollout (specs/001-java-go-python-corpus, specs/002-rust-corpus, specs/003-zig-corpus, specs/004-c-corpus), per the constitution's Corpus Scope & Language Rollout rule — Java, Go, Python, Rust, Zig, and C are all already complete. Cover the same CWE Top 25 taxonomy discipline, reconsidering the memory-safety and lifetime classes for C++'s distinct hybrid paradigm: unlike C (where all memory operations are unchecked and unmanaged), unlike Rust (where safety is enforced via borrow checker and `unsafe` blocks), and unlike Zig (where safety is controlled via `@setRuntimeSafety`), C++ blends manual pointer arithmetic, legacy C compatibility, and modern RAII constructs (`std::unique_ptr`, `std::shared_ptr`, `std::span`, `std::string_view`). Evaluate memory corruption (CWE-787, CWE-125, CWE-416, CWE-476, CWE-190) alongside C++-specific lifetime hazards (e.g. dangling `std::string_view` references, iterator invalidation, and object slicing). Establish C++'s distinct false-positive discipline axis: RAII and smart-pointer encapsulation — where raw pointers or resource handles are managed soundly within RAII wrappers with copy/move semantics, distinguishing semantic lifetime tracking from linters that flag all raw pointer or manual allocation operations by name. Include single-function, interprocedural, and cross-file depth samples with `SOURCE:` markers to support flow-fidelity scoring."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - C++ Corpus Parity with the Existing Taxonomy (Priority: P1) 🎯 MVP

A security benchmarking practitioner needs a synthetic corpus of intentionally vulnerable C++ code covering every applicable class from the established CWE Top 25 taxonomy, paired with gold-standard SARIF findings — so C++-capable static analysis tools can be evaluated with precision, recall, and F1 metrics under the identical standard applied to Java, Go, Python, Rust, Zig, and C.

**Why this priority**: C++ is one of the most widely analyzed languages in enterprise software and security auditing. Establishing baseline parity allows immediate benchmarking of C++ SAST tooling against the gold-standard harness.

**Independent Test**: Can be tested by generating `corpus/cpp/gold.sarif.json` from in-source `GOLD:` markers and running `tools/evaluate_scanner.py` using `corpus/cpp/gold.sarif.json` as both gold and scanner inputs, asserting precision = recall = 1.0, TP = total findings, FP = 0, FN = 0.

**Acceptance Scenarios**:

1. **Given** the C++ corpus files are authored, **When** `tools/generate_gold.py --language cpp` is run, **Then** it discovers all applicable C++ classes and emits a valid SARIF v2.1.0 document (`corpus/cpp/gold.sarif.json`).
2. **Given** the generated `corpus/cpp/gold.sarif.json`, **When** `tools/evaluate_scanner.py` is executed with the gold file as both inputs, **Then** the comparator reports 100% precision and recall with zero false positives or false negatives.
3. **Given** each vulnerable variant in `corpus/cpp/cwe-*/`, **When** inspected, **Then** it contains exactly one `// GOLD: CWE-XXX` comment on the line immediately preceding the vulnerable sink statement.
4. **Given** each negative sample in `corpus/cpp/cwe-*/`, **When** inspected, **Then** it contains zero `GOLD:` and zero `SOURCE:` markers and implements safe, idiomatic behavior.

---

### User Story 2 - Memory-Safety, Lifetime & Modern C++ Hazards (Priority: P2)

A security researcher needs C++ samples covering the memory-safety and lifetime vulnerability classes (CWE-787 Out-of-bounds Write, CWE-125 Out-of-bounds Read, CWE-416 Use After Free, CWE-476 NULL Pointer Dereference, CWE-190 Integer Overflow), authored to reflect both classic pointer misuse and modern C++ lifetime traps (e.g. dangling `std::string_view`, iterator invalidation, and `std::vector` reallocation during traversal).

**Why this priority**: Memory safety and object lifetimes are the primary sources of critical vulnerabilities in C++ codebases. Testing both low-level pointer bugs and modern STL lifetime pitfalls provides a comprehensive evaluation of scanner semantic depth.

**Independent Test**: Can be tested by verifying that scanners and gold files accurately isolate and locate the exact operations causing memory corruption or invalid reference dereferencing across all memory-safety classes.

**Acceptance Scenarios**:

1. **Given** a C++ sample writing past array or heap bounds (e.g. via unchecked index or `memcpy`), **Then** a CWE-787 finding is recorded at that write operation.
2. **Given** a C++ sample reading past allocated buffer bounds (e.g. string indexing without bounds checking), **Then** a CWE-125 finding is recorded at that read operation.
3. **Given** a C++ sample referencing freed memory (e.g., deleted object, dangling `std::string_view` to temporary `std::string`, or invalidated iterator), **Then** a CWE-416 finding is recorded at the point of invalid dereference.
4. **Given** a C++ sample dereferencing a potentially null pointer (e.g., unchecked `dynamic_cast` result or null optional), **Then** a CWE-476 finding is recorded at the dereference site.
5. **Given** a C++ sample multiplying or adding sizes resulting in arithmetic wrap-around before allocation, **Then** a CWE-190 finding is recorded at the arithmetic expression.

---

### User Story 3 - C++ RAII & Smart-Pointer False-Positive Discipline (Priority: P3)

A SAST evaluator needs negative samples in C++ where raw pointer operations or manual resource handles are encapsulated soundly within an RAII wrapper (e.g., custom deleter, Rule of 5 resource class, or `std::unique_ptr` management) — to measure whether scanners distinguish sound RAII encapsulation from genuine resource leaks and dangling pointers.

**Why this priority**: Syntactic scanners frequently flag `delete`, raw pointers, or manual allocation by name without verifying class invariants or destructor guarantees. This discipline layer provides a rigorous false-positive penalty for naive pattern matching.

**Independent Test**: Asserted via a dedicated contract test (`tests/contract/test_cpp_raii_discipline.py`) verifying that RAII negative samples properly encapsulate resource management and remain sound.

**Acceptance Scenarios**:

1. **Given** an RAII negative sample, **When** analyzed, **Then** resource allocation and destruction are strictly coupled to object lifetime with copy-constructors deleted or properly cloned.
2. **Given** a syntactic scanner that alerts on all occurrences of raw pointers or manual memory management, **When** evaluated against the C++ corpus, **Then** it incurs false positive penalties on the RAII negative samples.

---

### User Story 4 - Interprocedural & Cross-File Depth Coverage with Flow Fidelity (Priority: P2)

A benchmark user needs depth samples in C++ spanning function boundaries (`vuln_interproc_1.cpp`, `negative_interproc_1.cpp`) and translation unit boundaries (`vuln_crossfile_1/`, `negative_crossfile_1/`) with `SOURCE: CWE-XXX` markers, enabling evaluation via `tools/recall_by_shape.py` and `tools/score_codeflows.py`.

**Why this priority**: Aligns C++ with Features 005, 006, and 007, ensuring C++ depth samples support both sample-shape recall degradation analysis and SARIF `codeFlows` flow-fidelity scoring.

**Independent Test**: Run `tools/score_codeflows.py` against `corpus/cpp/gold.sarif.json` and verify `flow_matched == eligible` across all depth samples.

**Acceptance Scenarios**:

1. **Given** a C++ interprocedural depth sample, **When** inspected, **Then** it contains exactly 1 `// SOURCE: CWE-XXX` marker at the input entrypoint and 1 `// GOLD: CWE-XXX` marker at the sink in the same file.
2. **Given** a C++ cross-file depth sample group, **When** inspected, **Then** `// SOURCE: CWE-XXX` is placed in the entry translation unit (`handler.cpp`) and `// GOLD: CWE-XXX` is placed in the sink translation unit (`sink.cpp` / `database.cpp`).
3. **Given** `tools/score_codeflows.py --gold corpus/cpp/gold.sarif.json --scanner corpus/cpp/gold.sarif.json`, **Then** it reports 100% flow fidelity with zero wrong sources and zero missing flows.

---

### User Story 5 - Tooling Integration & Regression Protection (Priority: P1)

A developer maintaining Synth needs all existing tools, contract tests, and documentation updated to integrate C++ seamlessly, with hash pinning in `tests/contract/test_gold_files_unchanged.py` and taxonomy tracking in `corpus/TAXONOMY.md` and `corpus/STATUS.md`.

**Why this priority**: Guarantees that adding C++ adheres to Principle I, II, III, IV, and V without breaking or altering any of the 6 existing language corpora or baseline evaluation tools.

**Independent Test**: Run full `pytest` suite across `tests/unit/` and `tests/contract/`, confirming all tests pass.

**Acceptance Scenarios**:

1. **Given** `tools/generate_gold.py`, **When** invoked with `--language cpp`, **Then** it executes cleanly with exit code 0.
2. **Given** `tests/contract/test_corpus_self_consistency.py`, **When** run with `cpp`, **Then** it verifies deterministic SARIF generation and 100% precision/recall.
3. **Given** `tests/contract/test_gold_files_unchanged.py`, **When** run, **Then** it verifies the pinned SHA-256 hash for `corpus/cpp/gold.sarif.json` alongside the other six languages.

---

### Edge Cases

- How are C++ header files (`.hpp` / `.h`) handled in cross-file groups? All `.cpp` and `.hpp` files within a `vuln_crossfile_*` or `negative_crossfile_*` directory are inspected, requiring exactly 1 `GOLD:` and 1 `SOURCE:` marker across the entire directory group.
- How are exceptions and RAII unwinding represented? Flaws involving unhandled exceptions or resource leaks across `throw` points locate the `GOLD:` marker at the unreleased resource or missing catch boundary.
- What if a CWE class from `corpus/TAXONOMY.md` has no natural C++ equivalent? If a class is fundamentally inapplicable, it is omitted with an explicit rationale recorded in `corpus/TAXONOMY.md` (following the established taxonomy discipline).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide hand-authored synthetic C++ samples for all applicable CWE classes in `corpus/cpp/`.
- **FR-002**: Every vulnerable single-function variant (`vuln_variant_*.cpp`) MUST contain exactly one `// GOLD: CWE-XXX` marker matching the directory's CWE identifier.
- **FR-003**: Every clean negative sample (`negative_*.cpp`, `negative_interproc_*.cpp`, `negative_crossfile_*/`) MUST contain 0 `GOLD:` and 0 `SOURCE:` markers.
- **FR-004**: System MUST provide interprocedural (`vuln_interproc_1.cpp`) and cross-file (`vuln_crossfile_1/`) depth samples for all flow-bearing classes, each carrying exactly 1 `// SOURCE: CWE-XXX` and 1 `// GOLD: CWE-XXX` marker.
- **FR-005**: `tools/generate_gold.py` MUST accept `--language cpp`, validate marker consistency, and emit valid SARIF v2.1.0 to `corpus/cpp/gold.sarif.json`.
- **FR-006**: Generated gold SARIF for C++ MUST include `codeFlows` objects for all depth-eligible findings.
- **FR-007**: `corpus/TAXONOMY.md` and `corpus/TECHNIQUE_MAPPING.md` MUST be updated to record C++ class coverage and MITRE ATT&CK technique mappings.
- **FR-008**: `corpus/STATUS.md` MUST record the completion of C++ language rollout.
- **FR-009**: Contract tests in `tests/contract/test_corpus_self_consistency.py` and `tests/contract/test_gold_files_unchanged.py` MUST include C++.
- **FR-010**: `tools/evaluate_scanner.py` MUST remain bit-for-bit unchanged.

### Key Entities

- **C++ Corpus Directory (`corpus/cpp/`)**: Directory containing class subfolders (`cwe-XXX-...`), each containing C++ source files (`.cpp`, `.hpp`) and the derived `gold.sarif.json`.
- **C++ Gold SARIF (`corpus/cpp/gold.sarif.json`)**: Deterministic SARIF v2.1.0 ground truth file representing all true positive locations and code flows for C++.
- **RAII Discipline Negative Sample**: A sample utilizing modern C++ RAII semantics to ensure safe memory management despite raw resource operations.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `corpus/cpp/` achieves 100% class coverage for all applicable CWEs in `corpus/TAXONOMY.md` (expected 23 classes, matching C, Rust, and Zig).
- **SC-002**: `python tools/generate_gold.py --language cpp` executes in < 1 second and produces deterministic, structurally valid SARIF v2.1.0.
- **SC-003**: Gold-vs-gold self-consistency achieves 100% Precision, 100% Recall, 0 False Positives, and 0 False Negatives on `tools/evaluate_scanner.py`.
- **SC-004**: Gold-vs-gold flow-fidelity evaluation achieves 100% `flow_matched` with 0 `flow_wrong_source` and 0 `no_flow_reported` on `tools/score_codeflows.py`.
- **SC-005**: 100% of C++ CWE classes have valid, validated MITRE ATT&CK / ATLAS technique entries in `corpus/TECHNIQUE_MAPPING.md`.
- **SC-006**: The full test suite passes with 100% green status across all unit and contract tests.

## Assumptions

- C++ samples will target standard C++17 / C++20 idioms (supported by modern standard compilers and SAST tooling).
- The language identifier in `tools/generate_gold.py` CLI is `cpp`.
- Memory safety classes (CWE-787, CWE-125, CWE-416, CWE-476, CWE-190) are applicable to C++ due to its direct memory addressing and unmanaged pointer operations.
