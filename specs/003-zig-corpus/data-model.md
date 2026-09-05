# Phase 1 Data Model: Zig Synthetic Vulnerability Corpus

Extends `002-rust-corpus/data-model.md`'s entities with the fields this feature adds. Entities not
mentioned here (`GoldFinding`, `LanguageCorpus`) are unchanged in shape — Zig is simply a fifth
value in their existing `language` field.

## VulnerabilityClass (extended again)

| Field | Type | Notes |
|---|---|---|
| `cwe_id` | string | Unchanged. |
| `slug` | string | Unchanged. |
| `name` | string | Unchanged. |
| `applicable_languages` | set of `{java, go, python, rust, zig}` | **Extended**: `zig` added as a fifth possible member, decided independently per class (research.md #5/#6 — Zig's applicability for a given class does not mechanically follow Rust's). |
| `omission_reason` | string, optional | Unchanged in shape. Required to name *why* for Zig specifically when omitted, per FR-003. |
| `needs_3rd_variant` | boolean | Unchanged in shape and default; Zig's per-class value decided during corpus authoring, same rule as every prior language. |
| `requires_unsafe_boundary_negative` | boolean | Unchanged — this is Rust's field (`002-rust-corpus/data-model.md`), left as-is; not reused for Zig, which needs its own field below since the two languages' "boundary" concepts are mechanically different (research.md #1). |
| `requires_safety_boundary_negative` | boolean | **New, Zig-specific**. `true` for a class whose Zig vulnerable shape depends on an explicit runtime-safety-check toggle (`@setRuntimeSafety(false)`) or raw-memory reinterpretation (`@ptrCast`/`@ptrFromInt`) — CWE-787, CWE-125, CWE-476, CWE-502, CWE-094 (research.md #5/#7/#8). `false` for every other included class, including CWE-416, CWE-190, and CWE-362, whose Zig vulnerable shapes involve no such toggle (research.md #5/#6) — a narrower set than Rust's `requires_unsafe_boundary_negative` classes, by design, not omission. |

## Sample (extended again)

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python \| rust \| zig` | **Extended**: `zig` added. |
| `cwe_id` | string | Unchanged. |
| `kind` | `vulnerable \| negative` | Unchanged — a Safety-Boundary Negative Sample is still `kind = negative` (research.md #5, mirroring `002`'s own Unsafe-Boundary Negative Sample precedent: no new top-level kind, no new filename convention). |
| `variant_index` | integer, 1-3 | Unchanged. |
| `file_path` | string | `corpus/zig/cwe-<id>-<slug>/<vuln_variant_N \| negative_N>.zig` — same pattern, `.zig` extension, per the already-generic `contracts/corpus-layout.md`. |
| `marker_line` | integer, optional | Unchanged. |
| `negative_subtype` | `ordinary \| unsafe_boundary \| safety_boundary`, optional | **Extended**: the Rust-specific `unsafe_boundary` value (`002-rust-corpus/data-model.md`) is joined by a Zig-specific `safety_boundary` value, meaningful only for `kind = negative` on a class where `VulnerabilityClass.requires_safety_boundary_negative` is `true`. A `safety_boundary` negative sample contains the same safety-disabling construct as its class's vulnerable variants, made sound by an explicit, immediately-preceding validity check (research.md #5/#7/#8) — not merely the *absence* of that construct, the way an `ordinary` negative sample is. Corpus-authoring/review guidance (`docs/CORPUS.md`), not a `generate_gold.py` validation rule, exactly as `002` established for `unsafe_boundary`. |

**Validation rules** (unchanged from `002`, plus one addition):

- All rules from `002-rust-corpus/data-model.md`'s `Sample` entity apply unchanged to Zig samples.
- **New**: For any class where `VulnerabilityClass.requires_safety_boundary_negative` is `true`,
  at least one of that class's negative samples MUST have `negative_subtype = safety_boundary`
  (reviewed per `docs/CORPUS.md` guidance) — satisfies FR-007/SC-007. A class where this flag is
  `false` (CWE-416, CWE-190, CWE-362 among Zig's included classes) needs only an `ordinary`
  negative, per FR-007's explicit exemption — there is no "same mechanism, used safely" case to
  construct for these, since no distinguishing mechanism exists in their vulnerable shape at all.

## Illustrative example (not exhaustive — full table authored in `corpus/TAXONOMY.md`)

| cwe_id | slug | zig | requires_safety_boundary_negative | Zig-specific note |
|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | ✓ | true | `@setRuntimeSafety(false)` raw-pointer write past bounds |
| CWE-125 | out-of-bounds-read | ✓ | true | `@setRuntimeSafety(false)` raw-pointer read past bounds |
| CWE-416 | use-after-free | ✓ | **false** | ordinary allocator free+reuse — no toggle to over-flag (unlike Rust) |
| CWE-119 | memory-buffer-bounds | omitted | — | still subsumed by CWE-787/CWE-125 |
| CWE-476 | null-pointer-dereference | ✓ | true | disabled-safety optional `.?` unwrap on `null` |
| CWE-190 | integer-overflow | ✓ | **false** | wrapping operators (`+%`/`*%`), no toggle involved |
| CWE-362 | race-condition | ✓ | **false** | ordinary shared `var`, no toggle to over-flag (unlike Rust) |
| CWE-502 | deserialization-of-untrusted-data | ✓ | true | stdlib-only via `@ptrCast`/`@alignCast` |
| CWE-089 | sql-injection | ✓ | false | Direct idiomatic port, no safety-toggle involvement |

The full 23-class Zig list (research.md's projected total) is authored during implementation
against the pinned CWE Top 25 edition already recorded in `corpus/TAXONOMY.md`, not enumerated
here — consistent with how `001` and `002`'s own data models deferred their full per-language
tables to the same file.
