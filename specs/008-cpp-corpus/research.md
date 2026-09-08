# Phase 0 Research: C++ Synthetic Vulnerability Corpus

**Feature**: `specs/008-cpp-corpus/spec.md`  
**Status**: Complete  

## §1. The C++ Safety Model & False-Positive Discipline Axis

### Context & Problem
Every language in the Synth corpus brings a distinct safety model and false-positive discipline axis:
- **Rust**: Gated danger behind the `unsafe` keyword (`requires_unsafe_boundary_negative`).
- **Zig**: Gated danger behind safety-disabling intrinsics (`@setRuntimeSafety(false)`, `@ptrCast`, `@ptrFromInt`) (`requires_safety_boundary_negative`).
- **C**: Ungated, unstructured memory model with no compiler toggles or keywords; evaluated against banned-by-name standard library calls (`strcpy`, `memcpy`, `system`) (`requires_dangerous_function_negative`).

C++ occupies a unique hybrid position in programming language design:
1. It retains direct pointer manipulation, unmanaged memory allocation (`new`/`delete`, `malloc`/`free`), and pointer arithmetic inherited from C.
2. It provides modern standard library abstractions and language facilities: RAII (Resource Acquisition Is Initialization), smart pointers (`std::unique_ptr`, `std::shared_ptr`), container classes (`std::vector`, `std::string`), view types (`std::string_view`, `std::span`), and object lifetime guarantees (Rule of 0 / Rule of 5).

Because naive static analysis tools and linters often flag any manual resource handle, raw pointer, `delete`, or low-level memory operation by name without verifying class invariants, move semantics, or destructor execution, C++'s false-positive discipline axis is **RAII and Smart-Pointer Encapsulation**.

### Decision
Define C++'s false-positive discipline rule as **RAII Encapsulation Discipline** (`requires_raii_discipline_negative`).
A class flagged `requires_raii_discipline_negative: yes` MUST provide a `negative_2.cpp` sample where low-level memory, pointers, or resource handles are safely encapsulated within an RAII wrapper with strict lifetime guarantees (e.g. deleted copy constructors, valid move semantics, bounds-checked accessors, deterministic cleanup in destructors).

### Flagged Classes for C++ RAII Discipline (5 classes)
1. **CWE-787 (Out-of-bounds Write)**: `negative_2.cpp` wraps dynamic buffer in an RAII container enforcing bounds checking on writes before touching raw memory.
2. **CWE-125 (Out-of-bounds Read)**: `negative_2.cpp` wraps dynamic buffer/string in an RAII container enforcing bounds checking on reads before accessing raw memory.
3. **CWE-416 (Use After Free)**: `negative_2.cpp` uses RAII object management (`std::unique_ptr` with custom deleter or Rule-of-5 resource wrapper) to guarantee deterministic lifetime and prevent dangling reference dereferences.
4. **CWE-476 (NULL Pointer Dereference)**: `negative_2.cpp` wraps optional/nullable pointers in an RAII handle with checked accessors.
5. **CWE-502 (Deserialization of Untrusted Data)**: `negative_2.cpp` wraps untrusted buffer parsing in an RAII stream validator with rigorous length validation.

Classes excluded from C++ RAII discipline:
- **CWE-078**: In C++, OS command injection is handled via standard process spawning or argument vector escaping rather than RAII lifetime semantics.
- **CWE-094**: Function dispatch tables or callbacks do not rely on resource destruction invariants.
- **CWE-362**: Concurrency synchronization is handled via `std::mutex` and `std::lock_guard`, which is standard concurrency rather than memory lifetime overflagging.

---

## §2. C++ CWE Top 25 Taxonomy Decisions

### Applicable Classes (23 classes)
C++ supports the identical 23 applicable CWE Top 25 classes as C, Rust, and Zig:
1. `CWE-787`: Out-of-bounds Write
2. `CWE-079`: Cross-Site Scripting (needs 3rd variant)
3. `CWE-089`: SQL Injection (needs 3rd variant)
4. `CWE-416`: Use After Free
5. `CWE-078`: OS Command Injection (needs 3rd variant)
6. `CWE-020`: Improper Input Validation
7. `CWE-125`: Out-of-bounds Read
8. `CWE-022`: Path Traversal
9. `CWE-352`: Cross-Site Request Forgery
10. `CWE-434`: Unrestricted Upload of File with Dangerous Type
11. `CWE-862`: Missing Authorization
12. `CWE-476`: NULL Pointer Dereference
13. `CWE-287`: Improper Authentication
14. `CWE-190`: Integer Overflow or Wraparound
15. `CWE-502`: Deserialization of Untrusted Data
16. `CWE-798`: Use of Hard-coded Credentials
17. `CWE-918`: Server-Side Request Forgery
18. `CWE-306`: Missing Authentication for Critical Function
19. `CWE-362`: Race Condition
20. `CWE-269`: Improper Privilege Management
21. `CWE-094`: Code Injection
22. `CWE-863`: Incorrect Authorization
23. `CWE-276`: Incorrect Default Permissions

### Omitted Classes (2 classes)
- **CWE-077 (Command Injection - general)**: Subsumed by CWE-078.
- **CWE-119 (Improper Restriction of Operations within Memory Buffer Bounds)**: Subsumed by CWE-787 and CWE-125.

---

## §3. Flow-Bearing Classes & Depth Samples in C++

### 12 Flow-Bearing Classes
In alignment with all existing languages, the 12 flow-bearing classes for C++ are:
- `CWE-787`, `CWE-079`, `CWE-089`, `CWE-078`, `CWE-020`, `CWE-125`, `CWE-022`, `CWE-434`, `CWE-190`, `CWE-502`, `CWE-918`, `CWE-094`.

### Depth Sample Structure
- **Interprocedural (`vuln_interproc_1.cpp`, `negative_interproc_1.cpp`)**: Exactly 1 `// SOURCE: CWE-XXX` marker at entrypoint, exactly 1 `// GOLD: CWE-XXX` marker at the sink across a multi-function call chain.
- **Cross-File (`vuln_crossfile_1/`, `negative_crossfile_1/`)**: Provided for the 4 canonical cross-file classes (`CWE-022`, `CWE-078`, `CWE-089`, `CWE-787`). Exactly 1 `// SOURCE: CWE-XXX` in the source compilation unit (e.g. `handler.cpp`) and exactly 1 `// GOLD: CWE-XXX` in the sink compilation unit (e.g. `sink.cpp`).

---

## §4. Tooling Integration & Generator Changes

### CLI Arguments
`tools/generate_gold.py` `--language` choices updated from:
`choices=["java", "go", "python", "rust", "zig", "c"]`
to:
`choices=["java", "go", "python", "rust", "zig", "c", "cpp"]`

### Source File Parsing
- C++ source files use `.cpp` and headers use `.hpp` / `.h`.
- Native comment syntax `//` matches `MARKER_RE` (`// GOLD: CWE-XXX`) and `SOURCE_MARKER_RE` (`// SOURCE: CWE-XXX`).
- `tools/generate_gold.py` regex `^vuln_variant_(\d+)\.\w+$` matches `.cpp` files seamlessly without modifying file collection regexes.

---

## §5. Sample Count Summary

- **Total Applicable Classes**: 23
- **Single-Function Vulnerable Variants**: 49 (3 each for CWE-079, CWE-089, CWE-078; 2 each for the remaining 20)
- **Interprocedural Depth Vulnerable Variants**: 12 (1 for each flow-bearing class)
- **Cross-File Depth Vulnerable Groups**: 4 (1 for each of CWE-022, CWE-078, CWE-089, CWE-787)
- **Total Gold SARIF Findings**: 49 + 12 + 4 = 65 findings
- **Single-Function Negative Samples**: 28 (23 classes * 1 + 5 RAII discipline negatives)
- **Interprocedural Negative Samples**: 12
- **Cross-File Negative Groups**: 4
- **Total Negative Samples / Groups**: 44
