# Feature Specification: C# / .NET Synthetic Vulnerability Corpus

**Feature Branch**: `013-csharp-corpus`  
**Created**: 2026-09-09  
**Status**: Draft  

**Input**: User description: "Add a C# / .NET synthetic vulnerability corpus as the ninth language in the rollout (specs/001-java-go-python-corpus, specs/002-rust-corpus, specs/003-zig-corpus, specs/004-c-corpus, specs/008-cpp-corpus, specs/009-javascript-corpus), per the constitution's Corpus Scope & Language Rollout rule. Cover the same CWE Top 25 taxonomy discipline for managed runtime environments: 20 applicable classes (omitting memory safety classes CWE-787, CWE-125, CWE-416, identical to Java and Go). Establish C#'s distinct false-positive discipline axis: Safe API & Parameterization Discipline across 5 classes (CWE-089 FormattableString interpolation in FromSqlInterpolated, CWE-078 ProcessStartInfo.ArgumentList, CWE-022 Path.GetFullPath prefix canonicalization, CWE-502 System.Text.Json typed deserialization, and CWE-020 Regex timeout). Include single-function, interprocedural, and cross-file depth samples with `SOURCE:` markers to support flow-fidelity scoring, totaling 57 gold findings."

## User Scenarios & Testing

### User Story 1 - C# Corpus Parity with Existing Taxonomy (Priority: P1) 🎯 MVP

A security benchmarking practitioner needs a synthetic corpus of intentionally vulnerable C# code covering every applicable class from the established CWE Top 25 taxonomy, paired with gold-standard SARIF findings — so C#-capable static analysis tools (e.g. SonarQube, Roslyn analyzers, Snyk, CodeQL, Semgrep) can be evaluated with precision, recall, and F1 metrics under the identical standard applied to Java, Go, Python, Rust, Zig, C, C++, and JavaScript.

**Independent Test**: Generate `corpus/csharp/gold.sarif.json` from in-source `GOLD:` markers and run `tools/evaluate_scanner.py` using `corpus/csharp/gold.sarif.json` as both gold and scanner inputs, asserting precision = recall = 1.0, TP = 57, FP = 0, FN = 0.

**Acceptance Scenarios**:
1. **Given** the C# corpus files are authored, **When** `tools/generate_gold.py --language csharp` is run, **Then** it discovers all 20 applicable C# classes and emits a valid SARIF v2.1.0 document (`corpus/csharp/gold.sarif.json`).
2. **Given** the generated `corpus/csharp/gold.sarif.json`, **When** `tools/evaluate_scanner.py` is executed with the gold file as both inputs, **Then** the comparator reports 100% precision and recall with zero false positives or false negatives.
3. **Given** each vulnerable variant in `corpus/csharp/cwe-*/`, **When** inspected, **Then** it contains exactly one `// GOLD: CWE-XXX` comment on the line immediately preceding the vulnerable sink statement.
4. **Given** each negative sample in `corpus/csharp/cwe-*/`, **When** inspected, **Then** it contains zero `GOLD:` and zero `SOURCE:` markers.

---

### User Story 2 - Safe API & Parameterization False-Positive Discipline (Priority: P1)

A SAST evaluator needs negative samples in C# demonstrating modern, safe .NET APIs (`FromSqlInterpolated`, `ArgumentList`, `Path.GetFullPath`, `System.Text.Json`, `Regex` timeouts) — to measure whether scanners distinguish safe compiler-transformed and parameterized calls from genuine vulnerabilities.

**Independent Test**: Asserted via a dedicated contract test (`tests/contract/test_csharp_discipline.py`) verifying that discipline negative samples have no gold findings and penalize naive pattern-matching scanners.

**Acceptance Scenarios**:
1. **Given** `corpus/csharp/cwe-089-sql-injection/negative_2.cs`, **When** inspected, **Then** it uses `FromSqlInterpolated($"...")` where parameters are safely bound via `FormattableString`.
2. **Given** `corpus/csharp/cwe-078-os-command-injection/negative_2.cs`, **When** inspected, **Then** it uses `ProcessStartInfo` with `ArgumentList.Add(...)` and `UseShellExecute = false`.
3. **Given** `corpus/csharp/cwe-022-path-traversal/negative_2.cs`, **When** inspected, **Then** it canonicalizes paths via `Path.GetFullPath` and validates against base directory prefix.
4. **Given** `corpus/csharp/cwe-502-deserialization-of-untrusted-data/negative_2.cs`, **When** inspected, **Then** it uses strongly-typed `System.Text.Json.JsonSerializer.Deserialize<T>()`.
5. **Given** `corpus/csharp/cwe-020-improper-input-validation/negative_2.cs`, **When** inspected, **Then** it uses `Regex` with an explicit timeout.

---

### User Story 3 - Interprocedural & Cross-File Depth Coverage with Flow Fidelity (Priority: P2)

A benchmark user needs depth samples in C# spanning method boundaries (`vuln_interproc_1.cs`, `negative_interproc_1.cs`) and class/namespace boundaries (`vuln_crossfile_1/`, `negative_crossfile_1/`) with `SOURCE: CWE-XXX` markers, enabling evaluation via `tools/recall_by_shape.py` and `tools/score_codeflows.py`.

**Acceptance Scenarios**:
1. **Given** a C# interprocedural depth sample, **When** inspected, **Then** it contains exactly 1 `// SOURCE: CWE-XXX` marker at the input entrypoint and 1 `// GOLD: CWE-XXX` marker at the sink.
2. **Given** a C# cross-file depth group, **When** inspected, **Then** `// SOURCE: CWE-XXX` is in the entry class and `// GOLD: CWE-XXX` is in the sink class.
3. **Given** `tools/score_codeflows.py --gold corpus/csharp/gold.sarif.json --scanner corpus/csharp/gold.sarif.json`, **Then** it reports 100% flow fidelity.

---

### User Story 4 - Tooling Integration & Continuous Gating (Priority: P1)

A developer maintaining the test suite needs automated contract and self-consistency tests for C#, ensuring deterministic gold generation, marker line-number accuracy, and regression protection.

**Acceptance Scenarios**:
1. `tools/generate_gold.py --language csharp` outputs byte-identical `corpus/csharp/gold.sarif.json`.
2. `tests/contract/test_corpus_self_consistency.py` passes for `csharp`.
3. `tests/contract/test_gold_files_unchanged.py` pins C# gold file SHA-256.
4. `.github/workflows/ci.yml` validates `csharp` alongside all languages.

---

## Success Criteria

1. **SC-001 (Language Parity)**: All 20 applicable CWE Top 25 classes are represented in `corpus/csharp/cwe-*/`.
2. **SC-002 (Exact Finding Counts)**: Exactly 3 vulnerable variants for CWE-079, CWE-089, CWE-078; exactly 2 vulnerable variants for the remaining 17 classes; exactly 10 interprocedural depth variants; exactly 4 cross-file depth groups. Total gold findings = **57**.
3. **SC-003 (Deterministic SARIF)**: `tools/generate_gold.py --language csharp` produces a valid SARIF v2.1.0 document matching pinned SHA-256 ground truth.
4. **SC-004 (Discipline Protection)**: All 5 discipline negative samples verify that naive scanners incur false positive penalties.
5. **SC-005 (Full Test Suite Green)**: All contract and unit tests pass cleanly (`pytest tests/`).
