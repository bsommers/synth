# Phase 0 Research: Zig Synthetic Vulnerability Corpus

No `NEEDS CLARIFICATION` markers remained in the Technical Context after drafting it. The
decisions below record the reasoning behind choices that had more than one reasonable answer —
in particular, the memory-safety taxonomy reconsideration that is this feature's whole reason for
existing (spec FR-003), evaluated independently of Rust's own answers for the same four classes —
so `data-model.md`, `corpus/TAXONOMY.md`, and future readers know *why*, not just *what*.

## 1. Zig's safety model, and why it is not "the same trick as Rust, different syntax"

- **Decision**: Treat Zig's danger surface as fundamentally different in kind from Rust's, not
  merely differently spelled. Rust has a compile-time-enforced safe/unsafe partition: safe code
  cannot cause undefined behavior, full stop, and `unsafe { }` is the only door through it. Zig has
  no such partition at all — *any* Zig code can hold and dereference raw pointers, do pointer
  arithmetic, and reinterpret memory; what changes is whether **runtime safety checks** (bounds
  checks, overflow checks, null-optional-unwrap checks, etc.) are active. Those checks are on by
  default in `Debug`/`ReleaseSafe` build modes and off by default in `ReleaseFast`/`ReleaseSmall`,
  and can additionally be forced on or off for any scope via the `@setRuntimeSafety(bool)` builtin,
  regardless of build mode.
- **Rationale**: Getting this distinction right up front prevents two mistakes: (a) assuming Zig
  needs an "unsafe-equivalent" keyword search the way Rust did (it doesn't — there is no such
  keyword), and (b) assuming every memory-safety-adjacent class needs the same false-positive
  discipline Rust's did (it doesn't either — see #5 below, where the set of classes actually gated
  by an explicit toggle turns out to be smaller than Rust's `unsafe`-gated set).
- **Alternatives considered**: Model Zig's build-mode dependence directly (e.g., a sample is
  "vulnerable in ReleaseFast, safe in Debug") — rejected per spec Edge Cases: a sample's status as
  vulnerable or safe must be apparent from source alone, not from an external, unrecorded
  compilation flag. `@setRuntimeSafety(false)` and wrapping arithmetic operators (`+%`, `*%`) both
  give build-mode-*independent* vulnerable shapes instead, and are used throughout.

## 2. Marker format and generator CLI — no new capability needed

- **Decision**: Zig samples use the identical `// GOLD: CWE-<3-digit-id>` marker (Zig's line
  comment syntax is `//`, already covered by `contracts/marker-format.md`'s "native comment
  syntax" wording). The only code change needed anywhere in the existing tooling is adding
  `"zig"` to `generate_gold.py`'s `--language` choices — documented as a small addendum to
  `contracts/cli-generate.md` (see `contracts/cli-generate-zig-addendum.md`), following the exact
  precedent `specs/002-rust-corpus`'s own addendum already set.
- **Rationale**: Confirms, a second time, that this corpus's architecture needs no new capability
  per language — only content authoring and a one-line CLI choices-list entry.
- **Alternatives considered**: None — `tools/generate_gold.py`'s core logic was already verified
  language-agnostic when Rust was added (`specs/002-rust-corpus/research.md` #3); nothing about
  that verification is language-specific, so it still holds.

## 3. Nothing in this repository ever compiles a Zig sample

- **Decision**: Confirmed by inspecting `.github/workflows/tests.yml` and
  `tests/contract/test_corpus_self_consistency.py` directly (same check `002`'s research.md #1
  already did for Rust): this repository's own CI only ever installs Python and runs `pytest`.
  Java, Go, and Rust samples are never compiled today; Zig samples won't be either. No Zig
  toolchain is added anywhere in this repository.
- **Rationale**: Keeps this feature consistent with the existing, deliberate
  no-compilation-dependency posture. It also means the "which build mode" question from #1 is
  moot for this repository's own tooling — but the corpus still prefers build-mode-independent
  vulnerable shapes on principle, since a scanner integrator's own toolchain might compile these
  samples even if this repository doesn't.
- **Alternatives considered**: Actually compiling every Zig sample in CI (`zig build-obj` or
  similar) to catch syntax errors before merge — rejected for the same reason `002` rejected it
  for Rust: no precedent in `001`, and several memory-safety samples are deliberately written to
  demonstrate unsound operations a reviewer should read, not execute.

## 4. Idiomatic sink selection for Zig

- **Decision**: Where a Zig equivalent exists via a safety-check toggle or raw-memory
  reinterpretation, base its exact shape on Zig's own official language reference and standard
  library documentation (the `@setRuntimeSafety`, `@ptrCast`, `@ptrFromInt`, and wrapping-operator
  sections), continuing `001`/`002`'s "ground sink shapes in a citable reference, don't invent from
  first principles" discipline. Where a class is a web/service/OS-interaction pattern (SQL
  injection, path traversal, OS command injection, SSRF, etc.), use the closest
  standard-library-expressible shape — Zig's `std.process.Child` (process spawning) and
  `std.net.tcpConnectToHost` (a real, stdlib-provided TCP client, unlike Rust which needed a raw
  `TcpStream` for the same purpose) both give clean, dependency-free shapes.
- **Rationale**: Zig has no dedicated SAST benchmark suite to anchor against, similar to the gap
  `002`'s research.md #2 identified for Rust — grounding in the language's own reference
  documentation is the closest available substitute for "what an established benchmark suite
  already does."
- **Alternatives considered**: Same as `002`'s #2 — waiting for a mature Zig-specific SAST
  benchmark suite (none exists) — rejected as an indefinite blocker.

## 5. Memory-safety classes reconsidered for Zig (spec FR-003) — independent of Rust's answers

Each of the four classes already omitted for every prior memory-managed language, and already
decided for Rust via its `unsafe`-block mechanism, is re-evaluated here from scratch against
Zig's actual safety-check-toggle mechanism, per FR-003's explicit instruction not to assume Rust's
answers carry over.

- **CWE-787 (Out-of-bounds Write) — Decision: include.** `@setRuntimeSafety(false)` disables
  Zig's bounds checking for the scope it wraps; a pointer or slice write past its allocation's
  bounds inside that scope is undefined behavior, exactly as it would be with checks off in
  `ReleaseFast`. **Needs a Safety-Boundary Negative Sample** (the same disabled-safety write,
  guarded by an explicit bounds check immediately before it) — a scanner could otherwise over-flag
  every `@setRuntimeSafety(false)` occurrence regardless of context.
  **Rationale**: A genuine, idiomatic, citable Zig equivalent exists — the same bar every other
  class in this corpus is held to.
- **CWE-125 (Out-of-bounds Read) — Decision: include.** Mirror shape (`@setRuntimeSafety(false)`
  read past bounds). **Needs a Safety-Boundary Negative Sample**, same reasoning as CWE-787.
- **CWE-416 (Use After Free) — Decision: include, but via a mechanism that needs no
  Safety-Boundary Negative Sample.** Zig has no ownership system preventing a freed allocation's
  pointer from being reused — calling `allocator.destroy(ptr)` (or `allocator.free(slice)`) and
  then dereferencing the same pointer afterward is a plain, ordinary sequence of Zig statements,
  with no safety-check toggle or raw-memory-reinterpretation builtin involved at all. **Does not
  need a Safety-Boundary Negative Sample** (FR-007's exemption): there is no "flag every occurrence
  of X" over-flagging risk to guard against here, because there is no distinguishing syntactic
  marker `X` a naive scanner could pattern-match on in the first place — the ordinary negative
  sample (a value simply never freed while still in use) is sufficient, exactly like every
  non-memory-safety class's negative sample.
  **Rationale**: This is the clearest example of Zig's mechanism genuinely differing from Rust's,
  not just being spelled differently — Rust's use-after-free sample needed `unsafe` (accessing a
  raw pointer at all requires it), so Rust needed an Unsafe-Boundary Negative Sample for this
  class; Zig's raw pointers need no such ceremony, so the analogous need disappears.
- **CWE-119 (Improper Restriction of Operations within Memory Buffer Bounds) — Decision: remains
  omitted, independently re-derived.** This class is the parent category of CWE-787/CWE-125 and is
  already omitted for every other language as "subsumed, not duplicated separately" (the same
  reasoning CWE-077 gets relative to CWE-078, for every language including this one). Zig's
  inclusion of CWE-787 and CWE-125 as real, distinct classes means a third, separate CWE-119
  sample would duplicate the same underlying operations without adding distinguishable coverage —
  the same conclusion `002` reached for Rust, but re-derived here on Zig's own terms (spec User
  Story 2 Acceptance Scenario 4: reconsideration must not mean automatic inclusion, and must not
  mean automatic exclusion either — it means an independent decision that happens, in this case,
  to land in the same place).

## 6. Cross-cutting reconsideration: classes already split between Java/Go and Python

The same three classes `002`'s research.md #6 already re-examined for Rust are re-examined here
for Zig, independently:

- **CWE-476 (NULL Pointer Dereference) — Decision: include.** Zig's optional types (`?T`) require
  explicit unwrapping (`.?`, which panics on `null` when safety checks are active); wrapping that
  unwrap in `@setRuntimeSafety(false)` turns a `null` unwrap into undefined behavior instead of a
  panic — a real, idiomatic null-dereference shape. **Needs a Safety-Boundary Negative Sample**
  (the same disabled-safety unwrap, guarded by an explicit `if (value) |v|` / `orelse` check
  immediately before it).
  **Rationale**: Matches Java/Go's applicability reasoning (a real, checkable dereference hazard)
  more closely than Python's stated omission reason (no canonical SAST-rule target), the same
  conclusion `002` reached for Rust — reached independently here via Zig's own optional-unwrap
  mechanism rather than Rust's raw-pointer mechanism.
- **CWE-190 (Integer Overflow or Wraparound) — Decision: include, via a build-mode-independent
  mechanism.** Zig's default arithmetic operators (`+`, `-`, `*`) are safety-checked for overflow
  (panic when checks are active, undefined behavior when they're not) — but Zig also provides
  dedicated **wrapping operators** (`+%`, `-%`, `*%`) that *always* wrap on overflow, regardless of
  build mode or `@setRuntimeSafety`. Using `+%`/`*%` gives a deterministic, source-apparent
  vulnerable shape without depending on build mode at all (cleaner than Rust's own CWE-190 shape,
  which does depend on `--release`). **Does not need a Safety-Boundary Negative Sample**: there is
  no safety-check toggle involved — the wrapping operator itself is the vulnerable construct, and
  its negative-sample counterpart (`std.math.add`/`std.math.mul`, which return an error on
  overflow instead of wrapping) uses a completely different function, not the same operator guarded
  differently, so there is no "same mechanism, used safely" case to construct.
  **Rationale**: Matches Java/Go/Rust's applicability reasoning; Python's arbitrary-precision
  omission reasoning doesn't apply to Zig any more than it applied to Rust.
- **CWE-362 (Race Condition) — Decision: include, via a mechanism that needs no Safety-Boundary
  Negative Sample.** Zig has no ownership-based data-race prevention at all (no `Send`/`Sync`
  equivalent) — ordinary shared mutable `var` state accessed from multiple `std.Thread.spawn`
  closures with no `std.Thread.Mutex` is already a real, idiomatic data race, with no safety
  toggle or special builtin involved. **Does not need a Safety-Boundary Negative Sample**, for the
  same reason as CWE-416 above: there is no distinguishing syntactic marker to over-flag: the
  ordinary Mutex-guarded negative sample is sufficient.
  **Rationale**: This is the second clear example of Zig's mechanism genuinely differing from
  Rust's — Rust's `static mut` access itself requires `unsafe`, so Rust's CWE-362 sample needed an
  Unsafe-Boundary Negative Sample even though the *hazard* (an unguarded shared counter) is
  identical in shape to Zig's; Zig's plain `var` needs no such ceremony to access at all.

## 7. CWE-502 (Deserialization of Untrusted Data) — a stdlib-only Zig shape

- **Decision**: Reinterpret attacker-controlled bytes as a typed value via `@ptrCast`/`@alignCast`
  (`@as(*const Session, @ptrCast(@alignCast(untrusted_bytes.ptr))).*`), with no validation that the
  buffer is long enough or correctly aligned for the target type — a real, well-known Zig anti-
  pattern (the language reference's own `@ptrCast` documentation warns against exactly this use
  without a length/alignment check first). Kept stdlib-only, consistent with this corpus's
  no-third-party-dependency posture (Zig's package manager is deliberately never invoked by any
  sample, mirroring why Rust avoided `serde`/`bincode` in `002`'s research.md #7). **Needs a
  Safety-Boundary Negative Sample** (the same `@ptrCast` reinterpretation, performed only after
  validating the buffer's length against the target type's size).
  **Rationale**: Gives CWE-502 a genuine, idiomatic, stdlib-only Zig shape, and — like Rust's
  `transmute`-based shape — ties it into the same safety-toggle-adjacent theme as the memory-safety
  classes, rather than requiring a package-manager exception to the corpus's established
  conventions.

## 8. CWE-094 (Code Injection) — a stdlib-only Zig shape

- **Decision**: Zig's `std` has no `eval`/dynamic-interpreter primitive either. The idiomatic Zig
  equivalent reinterprets an attacker-influenced integer address as a function pointer via
  `@ptrFromInt` and calls it (`@as(*const fn () void, @ptrFromInt(untrusted_addr))()`) — a real,
  more severe (memory-unsafe arbitrary code execution, not interpreter-level) idiom, matching the
  reasoning `002`'s research.md #8 already used for Rust's `transmute`-based shape. **Needs a
  Safety-Boundary Negative Sample** (the same `@ptrFromInt` cast-and-call, restricted to a fixed,
  validated allow-list of known function addresses).
  **Rationale**: Consistent, stdlib-only, and keeps this class thematically tied to the same
  raw-memory-reinterpretation family as CWE-502, independently re-derived for Zig's own builtins.

## 9. Remaining parity classes — deferred to corpus authoring, not enumerated here

The ~14 remaining CWE Top 25 classes already applicable to every prior language (SQL injection,
XSS, OS command injection, path traversal, CSRF, unrestricted file upload, missing authorization,
improper authentication, hardcoded credentials, SSRF, missing authentication for critical
function, improper privilege management, incorrect authorization, incorrect default permissions,
improper input validation) translate to Zig via ordinary idiomatic porting with no special
taxonomy judgment call, using Zig's standard library equivalents (`std.process.Child`,
`std.net.tcpConnectToHost`, `std.fs`, `std.posix.fchmod`, etc.). Per `001`/`002`'s own division of
labor, these are finalized during this feature's own corpus-authoring tasks, not enumerated
line-by-line here.

## Summary table (decisions only; full per-class table lives in `corpus/TAXONOMY.md`)

| CWE | Prior-language precedent | Zig decision | Needs Safety-Boundary Negative? | Why (short) |
|---|---|---|---|---|
| CWE-787 | omitted (Java/Go/Python); include (Rust, via `unsafe`) | **include** | yes | `@setRuntimeSafety(false)` OOB write |
| CWE-125 | omitted (Java/Go/Python); include (Rust) | **include** | yes | `@setRuntimeSafety(false)` OOB read |
| CWE-416 | omitted (Java/Go/Python); include (Rust, via `unsafe`) | **include** | **no** | ordinary allocator free+reuse, no toggle involved |
| CWE-119 | omitted (all) | omitted | — | still subsumed by CWE-787/125 |
| CWE-476 | yes (Java/Go); omitted (Python); include (Rust, via `unsafe`) | **include** | yes | disabled-safety optional unwrap |
| CWE-190 | yes (Java/Go); omitted (Python); include (Rust, release-mode) | **include** | **no** | wrapping operators (`+%`/`*%`), build-mode-independent |
| CWE-362 | yes (Java/Go); omitted (Python); include (Rust, via `unsafe static mut`) | **include** | **no** | ordinary shared `var`, no toggle involved |
| CWE-502 | yes (all); include (Rust, via `unsafe` transmute) | **include** | yes | stdlib-only via `@ptrCast`/`@alignCast` |
| CWE-094 | yes (all); include (Rust, via `unsafe` fn-ptr transmute) | **include** | yes | stdlib-only via `@ptrFromInt` |
| ~14 other applicable classes | yes (all) | include, direct idiomatic port | no | No special judgment call needed |
| CWE-077 | omitted (all, subsumed by CWE-078) | omitted | — | Unchanged |

**Projected Zig total**: 23 applicable classes — tying Rust's count (20 parity + 3 new), but via a
genuinely different mechanism, and with a **narrower** Safety-Boundary Negative set (5 classes:
CWE-787, CWE-125, CWE-476, CWE-502, CWE-094) than Rust's Unsafe-Boundary Negative set (7 classes) —
because Zig's CWE-416 and CWE-362 hazards need no distinguishing syntactic marker to over-flag,
unlike Rust's, where accessing a raw pointer or a `static mut` always requires `unsafe` regardless
of context. Finalized in `corpus/TAXONOMY.md` during implementation.
