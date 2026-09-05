# Phase 1 Data Model: Rust Synthetic Vulnerability Corpus

Extends `001-java-go-python-corpus/data-model.md`'s entities with the fields this feature adds.
Entities not mentioned here (`GoldFinding`, `LanguageCorpus`) are unchanged in shape — Rust is
simply a fourth value in their existing `language` field.

## VulnerabilityClass (extended)

| Field | Type | Notes |
|---|---|---|
| `cwe_id` | string | Unchanged. |
| `slug` | string | Unchanged. |
| `name` | string | Unchanged. |
| `applicable_languages` | set of `{java, go, python, rust}` | **Extended**: `rust` added as a fourth possible member. A class's Rust applicability is decided independently of its Java/Go/Python applicability (research.md #4/#6) — Rust can include a class all three prior languages omit (CWE-787/125/416) or omit one all three include (none identified; see research.md #4's CWE-119 decision). |
| `omission_reason` | string, optional | Unchanged in shape. For Rust specifically, required to name *why*, not just copy a prior language's stated reason verbatim, per FR-003's "explicit include/omit decision with reasoning for each" (research.md #4 models this for all four memory-safety classes). |
| `needs_3rd_variant` | boolean | Unchanged in shape and default. Per-class Rust value is decided during corpus authoring, following the same rule as `001` (a 3rd variant adds robustness-testing value via a syntactically distinct but semantically equivalent sink form — e.g. `unsafe { *p.add(i) }` vs. `unsafe { p.offset(i as isize).write(v) }` for a pointer-arithmetic-style OOB-write variant). |
| `requires_unsafe_boundary_negative` | boolean | **New**. `true` for a class whose applicability depends on `unsafe` (research.md #4, #6: CWE-787, CWE-125, CWE-416, CWE-476, CWE-362, CWE-502, CWE-094) — signals that this class's negative sample set must include at least one Unsafe-Boundary Negative Sample (see `Sample.negative_subtype` below) in addition to (or in place of, for CWE-416, where an ordinary safe-Rust negative is structurally impossible) an ordinary negative sample. `false` for classes with no `unsafe` involvement, matching Java/Go/Python's existing negative-sample discipline unchanged. |

## Sample (extended)

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python \| rust` | **Extended**: `rust` added. |
| `cwe_id` | string | Unchanged. |
| `kind` | `vulnerable \| negative` | Unchanged — an Unsafe-Boundary Negative Sample is still `kind = negative` (research.md #5: no new top-level kind, no new filename convention). |
| `variant_index` | integer, 1-3 | Unchanged. |
| `file_path` | string | `corpus/rust/cwe-<id>-<slug>/<vuln_variant_N \| negative_N>.rs` — same pattern, `.rs` extension, per the already-generic `contracts/corpus-layout.md`. |
| `marker_line` | integer, optional | Unchanged. |
| `negative_subtype` | `ordinary \| unsafe_boundary`, optional | **New**, meaningful only for `kind = negative` on a class where `VulnerabilityClass.requires_unsafe_boundary_negative` is `true`. `unsafe_boundary` marks a negative sample whose content requirement (per research.md #5) is that it contains the same class of `unsafe` operation as the vulnerable variants, made sound by an explicit, immediately-preceding bounds/validity check (or, for CWE-416, by never reusing a raw pointer after it's converted back via `Box::from_raw`) — not merely the *absence* of `unsafe` the way an `ordinary` negative sample for a non-memory-safety class typically is. This field is corpus-authoring/review guidance (`docs/CORPUS.md`), not a `generate_gold.py` validation rule — the generator's existing "negative samples MUST NOT contain a marker" check applies identically to both subtypes. |

**Validation rules** (unchanged from `001`, plus one addition):

- All rules from `001-java-go-python-corpus/data-model.md`'s `Sample` entity apply unchanged to
  Rust samples (exactly one matching marker per vulnerable sample, zero markers per negative
  sample, contiguous `variant_index`, exact required variant count).
- **New**: For any class where `VulnerabilityClass.requires_unsafe_boundary_negative` is `true`,
  at least one of that class's negative samples MUST have `negative_subtype = unsafe_boundary`
  (reviewed per `docs/CORPUS.md` guidance, not machine-validated) — satisfies FR-007/SC-007. This
  is in addition to, not a replacement for, FR-006's existing "at least one negative sample per
  class" rule; a class may have both an `ordinary` negative (e.g. safe indexing with no `unsafe`
  at all) and an `unsafe_boundary` one, or, for CWE-416 specifically, only an `unsafe_boundary`
  one where no ordinary-negative shape is meaningfully distinct (safe Rust cannot express a
  use-after-free at all, so its only meaningful "negative" is the correctly-scoped `unsafe` case).

## Illustrative example (not exhaustive — full table authored in `corpus/TAXONOMY.md`)

| cwe_id | slug | rust | requires_unsafe_boundary_negative | Rust-specific note |
|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | ✓ | true | New for Rust — `unsafe` raw-pointer write past bounds |
| CWE-125 | out-of-bounds-read | ✓ | true | New for Rust — `unsafe` raw-pointer read past bounds |
| CWE-416 | use-after-free | ✓ | true | New for Rust — no ordinary-negative equivalent (see above) |
| CWE-119 | memory-buffer-bounds | omitted | — | Still subsumed by CWE-787/CWE-125 (research.md #4) |
| CWE-476 | null-pointer-dereference | ✓ | true | Rust follows Java/Go's `yes`, via `unsafe` raw-pointer null deref |
| CWE-190 | integer-overflow | ✓ | false | Rust follows Java/Go's `yes`, via release-mode wraparound (no `unsafe` needed) |
| CWE-362 | race-condition | ✓ | true | Rust follows Java/Go's `yes`, via `unsafe`-scoped shared mutable state |
| CWE-502 | deserialization-of-untrusted-data | ✓ | true | stdlib-only via `unsafe` transmute/`ptr::read`, not a crate dependency |
| CWE-089 | sql-injection | ✓ | false | Direct idiomatic port, no `unsafe` involvement |

The full 23-class Rust list (research.md's projected total) is authored during implementation
against the pinned CWE Top 25 edition already recorded in `corpus/TAXONOMY.md`, not enumerated
here — consistent with how `001`'s own data-model.md deferred its full per-language table to the
same file.
