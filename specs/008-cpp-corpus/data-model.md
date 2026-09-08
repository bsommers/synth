# Phase 1 Data Model: C++ Synthetic Vulnerability Corpus

Extends `004-c-corpus/data-model.md` and `007-codeflows-partial-credit/data-model.md` with C++ entities and fields.

## VulnerabilityClass (extended)

| Field | Type | Notes |
|---|---|---|
| `cwe_id` | string | Unchanged. |
| `slug` | string | Unchanged. |
| `name` | string | Unchanged. |
| `applicable_languages` | set of `{java, go, python, rust, zig, c, cpp}` | **Extended**: `cpp` added as a seventh language. |
| `omission_reason` | string, optional | Unchanged in shape. Required to record reasons for omissions (CWE-077, CWE-119). |
| `needs_3rd_variant` | boolean | Unchanged in shape and default. In C++, CWE-079, CWE-089, CWE-078 have `needs_3rd_variant = true`. |
| `is_flow_bearing` | boolean | Unchanged (12 flow-bearing classes across all systems). |
| `requires_unsafe_boundary_negative` | boolean | Rust-specific field. |
| `requires_safety_boundary_negative` | boolean | Zig-specific field. |
| `requires_dangerous_function_negative` | boolean | C-specific field. |
| `requires_raii_discipline_negative` | boolean | **New, C++-specific**. `true` for classes where C++ provides RAII/smart-pointer lifetime encapsulation distinguishing sound resource safety from naive raw pointer/allocation overflagging (CWE-787, CWE-125, CWE-416, CWE-476, CWE-502). |

## Sample (extended)

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python \| rust \| zig \| c \| cpp` | **Extended**: `cpp` added. |
| `cwe_id` | string | Unchanged. |
| `kind` | `vulnerable \| negative` | Unchanged. |
| `variant_index` | integer, 1-3 | Unchanged. |
| `file_path` | string | `corpus/cpp/cwe-<id>-<slug>/<filename>.cpp` (or headers `.hpp`). |
| `marker_line` | integer, optional | Line index of `// GOLD: CWE-XXX` or `// SOURCE: CWE-XXX`. |
| `negative_subtype` | `ordinary \| unsafe_boundary \| safety_boundary \| dangerous_function \| raii_discipline`, optional | **Extended**: adds `raii_discipline` for C++ negative samples safely encapsulating resource lifetime via RAII. |

## Validation Rules

1. **Vulnerable Single-Function Sample**: Exactly 1 `// GOLD: CWE-XXX` comment line immediately preceding the vulnerable sink operation. Zero `SOURCE:` markers.
2. **Interprocedural Depth Sample (`vuln_interproc_1.cpp`)**: Exactly 1 `// SOURCE: CWE-XXX` comment at entrypoint parameter/input and exactly 1 `// GOLD: CWE-XXX` comment at the vulnerable sink in the same file.
3. **Cross-File Depth Sample Group (`vuln_crossfile_1/`)**: Exactly 1 `// SOURCE: CWE-XXX` in the source file and exactly 1 `// GOLD: CWE-XXX` in the sink file across the directory group.
4. **Clean Negative Samples**: Zero `GOLD:` and zero `SOURCE:` markers across all files.
5. **RAII Discipline Negative Samples (`negative_2.cpp`)**: For classes with `requires_raii_discipline_negative = true`, `negative_2.cpp` must soundly manage resources via RAII, smart pointers, or container invariants.
