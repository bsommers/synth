# Phase 0 Research: Rust Synthetic Vulnerability Corpus

No `NEEDS CLARIFICATION` markers remained in the Technical Context after drafting it. The
decisions below record the reasoning behind choices that had more than one reasonable answer —
in particular, the memory-safety taxonomy reconsideration that is this feature's whole reason for
existing (spec FR-003) — so `data-model.md`, `corpus/TAXONOMY.md`, and future readers know *why*,
not just *what*.

## 1. Rust edition/toolchain pin, and confirming no compile step is needed

- **Decision**: Samples are authored against Rust 2021 edition, stable channel, with no minimum
  patch version pinned beyond "current stable" — mirroring how Java 17/Go 1.22/Python 3.11 were
  pinned in `001` as the *authoring* target, not a version this repository's own tooling installs
  or invokes. Verified directly against this repository's own CI (`.github/workflows/tests.yml`)
  and `tests/contract/test_corpus_self_consistency.py`: neither Java nor Go samples are ever
  compiled or executed by this project's own tests today — only Python (via `pytest`, for the
  generator/harness tooling itself) runs. `generate_gold.py` reads Rust source files as plain text
  via the same marker regex already used for Java/Go/Python; nothing about parsing Rust requires a
  Rust toolchain in this repository's own CI.
- **Rationale**: Keeps this feature consistent with the existing, deliberate stdlib-only,
  no-compilation-dependency posture (Technical Context in `001`'s own plan) — a scanner integrator
  brings their own Rust toolchain if their scanner needs to compile the corpus; this repository
  never needs one.
- **Alternatives considered**: Actually compiling every Rust sample in CI (e.g. via `cargo check`)
  to catch syntax errors before merge — rejected for this feature as new CI surface with no
  precedent in `001` (Java/Go samples aren't compile-checked either), and because several
  memory-safety samples are deliberately written to demonstrate unsound operations that a reviewer
  should read, not execute (see #5 below) — compiling them successfully doesn't prove anything the
  marker/self-consistency check doesn't already prove, and running them is explicitly out of
  scope.

## 2. Idiomatic sink selection for Rust, given immature Rust-specific SAST tooling

- **Decision**: Where a Rust equivalent exists via `unsafe`, base its exact shape on a real,
  citable source — a RustSec advisory, a documented `clippy` lint (e.g. `clippy::not_unsafe_ptr_arg_deref`,
  `clippy::transmute_ptr_to_ref`), or the Rustonomicon's own worked examples of undefined
  behavior — rather than inventing a contrived construct, continuing `001` research.md #2's
  "base sinks on an established reference" discipline. Where a class is fundamentally a
  web/service/OS-interaction pattern (SQL injection, path traversal, OS command injection, etc.),
  continue using the closest stdlib-expressible shape, same as Go's approach in `001` (Go also has
  no single dominant web framework in its corpus; samples there already use plain, minimal
  handler-function shapes rather than a real framework).
- **Rationale**: Unlike Java (OWASP Benchmark), Go (gosec's own tests), and Python (Bandit's own
  tests), there is no single dominant, mature Rust SAST tool with its own large test corpus to
  anchor against — Rust's security tooling ecosystem centers on `cargo-audit`/RustSec (a
  dependency-advisory database, not a static code-pattern scanner) and `clippy` (a lint tool with
  some security-adjacent lints, not a dedicated SAST tool). Grounding sink shapes in RustSec/
  Rustonomicon/clippy documentation instead is the closest available equivalent to "what an
  established benchmark suite already does," keeping samples realistic rather than artificial.
- **Alternatives considered**: Wait for a mature Rust SAST benchmark suite to reference directly —
  rejected, none exists today and blocking on one indefinitely defeats the purpose of adding Rust
  now. Inventing sink shapes from first principles with no citable reference — rejected per `001`
  research.md #2's own reasoning: risks non-idiomatic code no real scanner rule would target.

## 3. Marker format and generator CLI — no new capability needed

- **Decision**: Rust samples use the identical `// GOLD: CWE-<3-digit-id>` marker (Rust's line
  comment syntax is `//`, already covered by `contracts/marker-format.md`'s "native comment
  syntax" wording — no contract change needed there). `tools/generate_gold.py`'s core
  `generate_gold()` function is already 100% language-agnostic (verified by reading it directly —
  it operates on filename patterns and a plain-text regex, with zero Java/Go/Python-specific
  logic). The only code change needed anywhere in the existing tooling is adding `"rust"` to
  `argparse`'s `--language` choices list — a one-line change, documented as a small addendum to
  `contracts/cli-generate.md` (see `contracts/cli-generate-rust-addendum.md`).
- **Rationale**: Confirms the premise the user asked about directly — the corpus's architecture
  was already built generically enough that a fourth language needs no new IR, parser, or
  generator capability, only content authoring and one CLI choices-list entry.
- **Alternatives considered**: None — this is a verified fact about the existing codebase, not a
  design choice with real alternatives.

## 4. Memory-safety classes reconsidered for Rust (spec FR-003) — the feature's core decision

Each of the four classes already omitted for Java, Go, *and* Python for the same stated reason
(memory-managed runtime) is evaluated here on its own merits for Rust's `unsafe` capability,
per FR-003's explicit "record an explicit include/omit decision with reasoning for each" —
these decisions, once finalized, are what `corpus/TAXONOMY.md` will record as authoritative.

- **CWE-787 (Out-of-bounds Write) — Decision: include.** Rust's `unsafe` blocks allow writing
  through a raw pointer (e.g. `unsafe { *buf.as_mut_ptr().add(idx) = val }`) with no bounds check,
  unlike safe indexing (`buf[idx] = val`), which panics rather than corrupting memory. This is a
  real, well-documented category of Rust unsoundness (the Rustonomicon's own "Working with
  Unsafe" chapter uses exactly this shape as its canonical out-of-bounds example).
  **Rationale**: A genuine, idiomatic, citable Rust equivalent exists — the same bar `001`
  research.md #2 already sets for every other class.
- **CWE-125 (Out-of-bounds Read) — Decision: include.** Mirror shape: `unsafe { *buf.as_ptr()
  .add(idx) }` reading past the allocation, vs. safe indexing's panic-on-OOB-read.
  **Rationale**: Same as CWE-787 — direct, idiomatic, citable Rust unsoundness.
- **CWE-416 (Use After Free) — Decision: include.** `Box::into_raw` followed by
  `Box::from_raw` (which frees on drop) followed by a further dereference of the original raw
  pointer is a real, documented use-after-free shape unique to manual unsafe pointer management —
  safe Rust's ownership model makes this a compile error, so there is no safe-code equivalent, but
  `unsafe` code can still reintroduce it.
  **Rationale**: A genuine idiomatic equivalent exists once `unsafe` is in scope, closing a gap no
  prior language in this corpus could demonstrate at all.
- **CWE-119 (Improper Restriction of Operations within Memory Buffer Bounds) — Decision: remains
  omitted, same reasoning extended to Rust.** This class is the parent category of CWE-787/CWE-125
  and is already omitted for Java/Go/Python as "subsumed, not duplicated separately" (matching how
  CWE-077 is subsumed by CWE-078 for every language, including this feature). Once CWE-787 and
  CWE-125 are both included for Rust, a third, separate CWE-119 sample would duplicate the same
  underlying operation shape without adding distinguishable coverage.
  **Rationale**: Reconsideration does not mean automatic inclusion (spec User Story 2 Acceptance
  Scenario 4) — the existing subsumption reasoning for this specific class is not memory-safety-
  environment-dependent, so it applies to Rust exactly as it already applies to every other
  language, for the same reason, not by default inertia.

## 5. False-positive discipline at the safe/`unsafe` boundary (spec FR-007, User Story 3)

- **Decision**: For each included memory-safety class, the "Unsafe-Boundary Negative Sample"
  demonstrates the same `unsafe` operation guarded by an explicit, immediately-preceding
  bounds/validity check in the same function — e.g. `if idx < buf.len() { unsafe { *buf
  .as_mut_ptr().add(idx) = val } }` for CWE-787/CWE-125, or a raw pointer that is never
  dereferenced again after being converted back via `Box::from_raw` for CWE-416. This remains a
  `negative_N.rs` file under the existing corpus-layout contract (no new filename convention or
  marker-format rule needed — `contracts/marker-format.md`'s existing "negative samples MUST NOT
  contain a marker" rule already covers it structurally); the semantic requirement that its
  `unsafe` block actually be sound is corpus-authoring guidance (`docs/CORPUS.md`), not a
  machine-checkable generator rule, since "is this specific bounds check actually sufficient" is a
  human-reviewable judgment the same way "is this SQL query actually parameterized" already is for
  CWE-089's existing negative samples.
- **Rationale**: Directly satisfies FR-007/SC-007 without inventing new corpus machinery — reuses
  the negative-sample concept every other class already has, just with content guidance specific
  to what makes an `unsafe` block sound.
- **Alternatives considered**: A new, distinctly-named file type (e.g. `unsafe_negative_N.rs`) —
  rejected as unnecessary; it is still structurally an ordinary negative sample to
  `generate_gold.py` and to the evaluation harness, and a new filename pattern would need its own
  contract change for zero behavioral benefit.

## 6. Cross-cutting reconsideration: classes already split between Java/Go and Python

Three classes are already `yes` for Java and Go but `omitted` for Python specifically (not for
the memory-management reason FR-003 targets, but for other stated reasons). Per spec Assumptions,
these fall under FR-004's general per-class rule, not FR-003 — but FR-004 still requires an
explicit decision, not silent copying of either precedent:

- **CWE-476 (NULL Pointer Dereference) — Decision: include, following Java/Go's precedent, not
  Python's.** Safe Rust has no null pointers (`Option<T>` replaces them; `.unwrap()` on `None`
  panics, which is arguably even less canonical a SAST target than Java NPE, matching Python's own
  omission reasoning). However, `unsafe` raw-pointer code can hold and dereference a genuinely
  null raw pointer (`unsafe { *ptr }` where `ptr: *const T` is null) — a real, `clippy`-documented
  unsoundness pattern distinct from safe Rust's `Option` handling.
  **Rationale**: Rust's `unsafe`-scoped raw-pointer null dereference is a closer idiomatic match to
  Java NPE/Go nil-deref's "canonical SAST-rule target" bar than Python's `None`-attribute-error
  omission reasoning; the negative sample uses a null check before dereference (or safe `Option`
  handling entirely), continuing the same false-positive discipline as #5 above.
- **CWE-190 (Integer Overflow or Wraparound) — Decision: include, following Java/Go's precedent.**
  Unlike Python's arbitrary-precision integers (the stated Python omission reason), Rust's
  fixed-width integer arithmetic silently wraps in `--release` builds by default (`overflow-checks
  = false` is the default release profile setting) while panicking in debug builds — a genuine,
  idiomatic fixed-width-wraparound shape, matching Java/Go's own applicability reasoning far more
  than Python's.
  **Rationale**: The underlying condition Java/Go's `yes` decision targets (silent fixed-width
  wraparound) is real and idiomatic in Rust; Python's omission reasoning (arbitrary precision)
  simply does not apply to Rust at all.
- **CWE-362 (Race Condition) — Decision: include, following Java/Go's precedent.** Rust's
  ownership/`Send`/`Sync` model prevents most data races at compile time in safe code, but shared
  mutable state via `unsafe` (e.g. a `static mut` accessed from multiple threads with no
  synchronization) reintroduces a real, idiomatic, `unsafe`-scoped data race — distinct from
  Python's stated omission reason (no canonical static-analysis rule for this in mainstream Python
  SAST tools).
  **Rationale**: Java/Go's applicability reasoning (a real, checkable concurrency hazard) matches
  Rust's `unsafe`-scoped shared-mutable-state hazard; Python's omission reasoning doesn't carry
  over because it was about SAST-tool maturity, not language semantics, and doesn't speak to
  Rust's situation either way.

## 7. CWE-502 (Deserialization of Untrusted Data) — a stdlib-only Rust shape, not a crate dependency

- **Decision**: Rather than depending on a third-party (de)serialization crate (`serde`, `bincode`,
  etc.) purely to get a recognizable API name — which would be the first corpus sample in any
  language to reference a non-stdlib dependency, breaking the project's existing "self-contained,
  no third-party framework imports" posture (`docs/CORPUS.md`) — the Rust sample instead
  reinterprets attacker-controlled bytes as a typed value via `unsafe` (`std::mem::transmute` or
  `std::ptr::read` from an untrusted byte buffer), with no validation that the bytes are actually a
  valid instance of the target type. This is a real, documented Rust anti-pattern (the
  Rustonomicon explicitly warns against `transmute`-ing untrusted data) and keeps the sample
  stdlib-only.
  **Rationale**: Preserves the corpus's existing no-third-party-dependency discipline while still
  giving CWE-502 a genuine, citable, idiomatic Rust shape — and, notably, ties this class into the
  same `unsafe`-scoped theme as the memory-safety classes above, rather than requiring a
  crate-based exception to the corpus's established conventions.
- **Alternatives considered**: Referencing `serde`/`bincode` by name in the sample purely as an
  uncompiled, illustrative pattern (since no sample in this corpus is ever compiled — see #1) —
  rejected as an unnecessary, precedent-breaking exception when a real stdlib-only `unsafe` shape
  already exists and is arguably more Rust-specific and severe (undefined behavior, not just a
  logic bug) than a crate-based deserialization gadget chain would be.

## 8. Remaining parity classes — deferred to corpus authoring, not enumerated here

The ~14 remaining CWE Top 25 classes already applicable to Java, Go, and Python (SQL injection,
XSS, OS command injection, path traversal, CSRF, unrestricted file upload, missing authorization,
improper authentication, hardcoded credentials, SSRF, missing authentication for critical
function, improper privilege management, incorrect authorization, incorrect default permissions,
improper input validation) translate to Rust via ordinary idiomatic porting with no special
taxonomy judgment call — each gets a stdlib-expressible Rust shape analogous to its Go/Java
equivalent (Go already sets the "no dominant framework, plain handler-function shapes" precedent
this corpus follows for web-adjacent classes). Per `001`'s own division of labor (research.md
recorded the *process* for choosing sink shapes; `corpus/TAXONOMY.md` and the samples themselves
were authored during implementation, not written out in the plan), these are finalized during this
feature's own corpus-authoring tasks, not enumerated line-by-line here.

One class gets special mention for its own `unsafe`-flavored idiom rather than a direct port:
**CWE-094 (Code Injection)** — Rust's `std` has no `eval`/dynamic-interpreter primitive the way
Java/Go/Python's corpora likely use (a scripting-engine `eval` or equivalent). The idiomatic Rust
equivalent instead uses `unsafe` function-pointer transmutation — reinterpreting
attacker-influenced data (a byte sequence, an address) as a callable function pointer and invoking
it (`unsafe { transmute::<*const (), fn()>(untrusted) () }`) — which is a real, documented,
significantly more severe idiom (memory-unsafe arbitrary code execution, not interpreter-level
code execution) than a scripting `eval`, and keeps this class stdlib-only and thematically
consistent with the rest of this feature's `unsafe`-scoped additions. The exact code shape is
finalized during corpus authoring, not locked in here.

## Summary table (decisions only; full per-class table lives in `corpus/TAXONOMY.md`)

| CWE | Java/Go/Python precedent | Rust decision | Why (short) |
|---|---|---|---|
| CWE-787 | omitted (all three) | **include** | Real `unsafe` OOB-write shape exists |
| CWE-125 | omitted (all three) | **include** | Real `unsafe` OOB-read shape exists |
| CWE-416 | omitted (all three) | **include** | Real `unsafe` UAF shape exists |
| CWE-119 | omitted (all three) | omitted | Still subsumed by CWE-787/125, even for Rust |
| CWE-476 | yes (Java/Go), omitted (Python) | **include** | `unsafe` raw-pointer null-deref matches Java/Go's bar |
| CWE-190 | yes (Java/Go), omitted (Python) | **include** | Release-mode wraparound matches Java/Go's bar |
| CWE-362 | yes (Java/Go), omitted (Python) | **include** | `unsafe`-scoped shared mutable state matches Java/Go's bar |
| CWE-502 | yes (all three) | **include**, stdlib-only via `unsafe` transmute/ptr::read | Avoids a third-party-crate exception |
| CWE-094 | yes (all three) | **include**, via `unsafe` fn-pointer transmute, not `eval` | No stdlib interpreter; more severe, still stdlib-only |
| ~14 other applicable classes | yes (all three) | include, direct idiomatic port | No special judgment call needed |
| CWE-077 | omitted (all three, subsumed by CWE-078) | omitted | Unchanged — still subsumed |

**Projected Rust total**: 23 applicable classes (20 parity + CWE-787/125/416), the highest of any
language in this corpus so far (Java/Go: 20, Python: 17) — finalized in `corpus/TAXONOMY.md`
during implementation.
