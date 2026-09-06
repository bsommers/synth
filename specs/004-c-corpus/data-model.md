# Phase 1 Data Model: C Synthetic Vulnerability Corpus

Extends `003-zig-corpus/data-model.md`'s entities with the fields this feature adds. Entities not
mentioned here (`GoldFinding`, `LanguageCorpus`) are unchanged in shape — C is simply a sixth value
in their existing `language` field.

## VulnerabilityClass (extended again)

| Field | Type | Notes |
|---|---|---|
| `cwe_id` | string | Unchanged. |
| `slug` | string | Unchanged. |
| `name` | string | Unchanged. |
| `applicable_languages` | set of `{java, go, python, rust, zig, c}` | **Extended**: `c` added as a sixth possible member, decided independently per class (research.md §5/§6/§7 — C's applicability for a given class follows neither Rust's nor Zig's mechanically). |
| `omission_reason` | string, optional | Unchanged in shape. Required to name *why* for C specifically when omitted, per FR-003 — and for CWE-119 the recorded reason is materially longer than Rust's or Zig's, since C is the only language where the unbounded-library-function counter-argument had to be defeated (research.md §5). |
| `needs_3rd_variant` | boolean | Unchanged in shape and default. C's values match the existing three classes: CWE-079, CWE-089, CWE-078. |
| `requires_unsafe_boundary_negative` | boolean | Unchanged — Rust's field (`002-rust-corpus/data-model.md`), left as-is; not reused for C. |
| `requires_safety_boundary_negative` | boolean | Unchanged — Zig's field (`003-zig-corpus/data-model.md`), left as-is; not reused for C. C needs its own field below because what a naive C scanner over-flags is not a language construct at all (research.md §1/§2). |
| `requires_dangerous_function_negative` | boolean | **New, C-specific**. `true` for a class whose C vulnerable shape is expressed through a standard-library function a name-based scanner would flag on sight — CWE-787, CWE-125, CWE-502 (`strcpy`/`memcpy`/`strlen`) and CWE-078 (`system`), per research.md §5/§6/§8. `false` for every other included class, including CWE-416, CWE-476, CWE-094, CWE-190, and CWE-362 (research.md §5/§6). This is the **narrowest** of the three boundary sets (4, vs. Rust's 7 and Zig's 5), and it is not a subset of either: it drops CWE-476 and CWE-094 that both predecessors flag, and adds CWE-078 that neither does. |

**Why a third field rather than reusing Zig's**: `requires_safety_boundary_negative` asserts
something specific — that the class's vulnerable shape depends on an explicit *safety-check toggle*.
No C shape does, because C has no such toggle (research.md §1). Overloading Zig's field to mean
"whatever plays the boundary role in this language" would erase exactly the distinction the three
features were written to surface, and would make the per-language sets look interchangeable when
they are structurally different things: a keyword region, a safety toggle, and a call name.

## Sample (extended again)

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python \| rust \| zig \| c` | **Extended**: `c` added. |
| `cwe_id` | string | Unchanged. |
| `kind` | `vulnerable \| negative` | Unchanged — a Dangerous-Function Negative Sample is still `kind = negative`, following `002`/`003`'s precedent: no new top-level kind, no new filename convention. |
| `variant_index` | integer, 1-3 | Unchanged. |
| `file_path` | string | `corpus/c/cwe-<id>-<slug>/<vuln_variant_N \| negative_N>.c` — same pattern, `.c` extension, per the already-generic `contracts/corpus-layout.md`. |
| `marker_line` | integer, optional | Unchanged. `// GOLD: CWE-XXX` is valid C99+ line-comment syntax, so no marker-format change is needed (research.md §3). |
| `negative_subtype` | `ordinary \| unsafe_boundary \| safety_boundary \| dangerous_function`, optional | **Extended**: joined by a C-specific `dangerous_function` value, meaningful only for `kind = negative` on a class where `VulnerabilityClass.requires_dangerous_function_negative` is `true`. Such a sample calls the **same standard-library function** as its class's vulnerable variants, in a way that is provably sound in context — a destination whose size is known to exceed the source's, a length derived from the source's own allocation, or a fully literal non-attacker-influenced argument (research.md §2/§5/§6) — rather than merely *avoiding* the function, the way an `ordinary` negative sample does. Corpus-authoring/review guidance (`docs/CORPUS.md`), not a `generate_gold.py` validation rule, exactly as `002` and `003` established for their own subtypes. |

**Validation rules** (unchanged from `002`/`003`, plus one addition):

- All rules from `002-rust-corpus/data-model.md`'s and `003-zig-corpus/data-model.md`'s `Sample`
  entities apply unchanged to C samples.
- **New**: For any class where `VulnerabilityClass.requires_dangerous_function_negative` is `true`,
  at least one of that class's negative samples MUST have `negative_subtype = dangerous_function`
  (reviewed per `docs/CORPUS.md` guidance) — satisfies FR-007/SC-007. A class where this flag is
  `false` needs only an `ordinary` negative, per FR-007's explicit exemption: there is no "same
  function, called safely" case to construct when the shape routes through no flaggable function at
  all (CWE-416's `free`, CWE-476's `malloc`, CWE-094's bare cast, CWE-190's arithmetic, CWE-362's
  `pthread_*`).
- **New**: A `dangerous_function` negative sample MUST NOT be merely the vulnerable variant with the
  call removed — the flagged call MUST still be present, or the sample fails to exercise the
  by-name over-flagging axis it exists to measure (SC-007).

## Illustrative example (not exhaustive — full table authored in `corpus/TAXONOMY.md`)

| cwe_id | slug | c | requires_dangerous_function_negative | C-specific note |
|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | ✓ | true | unchecked indexed write **and** `strcpy` into an undersized destination |
| CWE-125 | out-of-bounds-read | ✓ | true | unchecked indexed read **and** `memcpy`/`strlen` past the source's bounds |
| CWE-502 | deserialization-of-untrusted-data | ✓ | true | `memcpy` into a struct with no length validation |
| CWE-078 | os-command-injection | ✓ | **true** | `system()` — flagged by name by every real C linter; **unique to C**, `false` for Rust and Zig |
| CWE-416 | use-after-free | ✓ | **false** | `free` then dereference — `free` is unbannable, so nothing to over-flag |
| CWE-476 | null-pointer-dereference | ✓ | **false** | unchecked `malloc` dereference — no keyword, no toggle, no flaggable call (**differs from both** Rust and Zig) |
| CWE-094 | code-injection | ✓ | **false** | bare cast of an untrusted integer to a function pointer (**differs from both**) |
| CWE-190 | integer-overflow | ✓ | false | unsigned allocation-size wraparound; arithmetic, not a call |
| CWE-362 | race-condition | ✓ | false | unguarded shared global across `pthread` threads |
| CWE-119 | memory-buffer-bounds | omitted | — | still subsumed by CWE-787/CWE-125; the unbounded-copy family is carried as *variants* of those classes, and its by-name profile is measured by the Dangerous-Function layer (research.md §5) |

The full 23-class C list (research.md §8's projected total) is authored during implementation against
the pinned CWE Top 25 edition already recorded in `corpus/TAXONOMY.md`, not enumerated here —
consistent with how `001`, `002`, and `003`'s own data models deferred their full per-language
tables to the same file.
