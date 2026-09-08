# Implementation Plan: C++ Synthetic Vulnerability Corpus

**Branch**: `008-cpp-corpus` | **Date**: 2026-09-08 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/008-cpp-corpus/spec.md`

## Summary

Extend the synthetic vulnerability corpus with C++ as the seventh language, per the constitution's language-rollout rule (Java, Go, Python, Rust, Zig, and C already at full coverage). 

Key architectural and taxonomic pillars:
1. **Taxonomy Parity & Applicability**: 23 applicable CWE Top 25 classes (same as C, Rust, and Zig), tying their coverage counts.
2. **Distinct False-Positive Discipline Axis**: RAII and smart-pointer encapsulation (`requires_raii_discipline_negative`). Naive linters often flag raw pointer manipulation, manual allocation, or low-level memory access on sight. C++ negative discipline tests sound RAII encapsulation across 5 classes (`CWE-787`, `CWE-125`, `CWE-416`, `CWE-476`, `CWE-502`).
3. **Depth & Flow-Fidelity Coverage**: 12 flow-bearing classes with `vuln_interproc_1.cpp` (and clean `negative_interproc_1.cpp`), plus 4 pilot cross-file sample groups (`vuln_crossfile_1/`, `negative_crossfile_1/`), all annotated with `SOURCE:` markers for SARIF `codeFlows` generation.
4. **Generator & Evaluator Integrity**: `tools/generate_gold.py` adds `cpp` to `--language` choices. `tools/evaluate_scanner.py` remains bit-for-bit unchanged.

Projected Result: 23 applicable classes; 49 single-function vulnerable variants; 12 interprocedural depth variants; 4 cross-file depth variants (65 total findings in `corpus/cpp/gold.sarif.json`); 28 single-function negative samples; 12 interprocedural negative samples; 4 cross-file negative groups.

## Technical Context

**Language/Version**: Standard modern C++ (C++17/C++20 idioms) for sample source files (`.cpp`, `.hpp`). Python 3.11+ stdlib for tooling.
**Primary Dependencies**: None (stdlib only for tooling; standard C++ library for corpus samples).
**Testing**: `pytest` running `tests/unit/` and `tests/contract/`.
**Target Platform**: Linux / CI runner.
**Constraints**: 
- Every sample self-contained (no external network, no real credentials).
- Memory-safety samples prohibited from containing real exploit primitives/shellcode.
- Evaluator `tools/evaluate_scanner.py` immutable.

## Constitution Check

| Principle | Check | Result |
|---|---|---|
| I. Gold Standard Supremacy | `corpus/cpp/gold.sarif.json` derived strictly from in-source `GOLD:` and `SOURCE:` markers via `tools/generate_gold.py`. | PASS |
| II. Deterministic, Reproducible Comparison | Output order and SARIF structure completely deterministic; no compiler-dependent undefined behavior used as vulnerability discriminator. | PASS |
| III. CLI-First, Pipeline-Native | `tools/generate_gold.py --language cpp` operates cleanly via standard CLI. | PASS |
| IV. Test-First for Scoring Logic | Evaluator is untouched; self-consistency contract test parameterized for C++; new RAII discipline contract test added. | PASS |
| V. Standards-Compliant, Explicit Extension | Emits valid SARIF v2.1.0 with standard `codeFlows` / `threadFlows`. | PASS |
| Corpus Scope & Language Rollout | Follows sequential language rollout discipline as seventh language. | PASS |

## Project Structure

### Documentation & Specification
```text
specs/008-cpp-corpus/
├── spec.md
├── checklists/
│   └── requirements.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── cli-generate-cpp-addendum.md
├── plan.md
└── tasks.md
```

### Source Code & Test Artifacts
```text
corpus/
├── TAXONOMY.md            # extended: C++ column and RAII discipline column added
├── STATUS.md              # extended: cpp complete entry recorded
├── TECHNIQUE_MAPPING.md   # extended: C++ technique mappings added
└── cpp/
    └── cwe-<id>-<slug>/
        ├── vuln_variant_1.cpp
        ├── vuln_variant_2.cpp
        ├── vuln_variant_3.cpp       # for CWE-079, CWE-089, CWE-078
        ├── vuln_interproc_1.cpp     # for 12 flow-bearing classes
        ├── vuln_crossfile_1/        # for CWE-022, 078, 089, 787
        ├── negative_1.cpp
        ├── negative_2.cpp           # for 5 RAII discipline classes
        ├── negative_interproc_1.cpp # for 12 flow-bearing classes
        ├── negative_crossfile_1/    # for CWE-022, 078, 089, 787
        └── gold.sarif.json

tools/
└── generate_gold.py       # updated: choices includes "cpp"

tests/
├── fixtures/
│   └── cpp_raii_over_flagging_scanner.sarif.json
└── contract/
    ├── test_corpus_self_consistency.py  # updated: includes "cpp"
    ├── test_gold_files_unchanged.py     # updated: pinned sha256 for cpp
    └── test_cpp_raii_discipline.py       # new: RAII false-positive test
```
