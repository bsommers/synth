# Corpus Taxonomy

Authoritative source for which CWE Top 25 classes apply to which language, how many vulnerable
variants each class requires, and why any class is omitted for a language. Every
`corpus/<language>/cwe-<id>-<slug>/` directory name and variant count derives from this table.
See [research.md #1](../specs/001-java-go-python-corpus/research.md) (taxonomy edition) and
[research.md #4](../specs/001-java-go-python-corpus/research.md) (variant strategy) for Java/Go/
Python; see [specs/002-rust-corpus/research.md](../specs/002-rust-corpus/research.md) (§4, §6,
§7, §8) for how every Rust decision below was reached; see
[specs/003-zig-corpus/research.md](../specs/003-zig-corpus/research.md) (§5, §6, §7, §8) for how
every Zig decision below was reached **independently** of Rust's — Zig has no `unsafe` keyword or
ownership system, so its memory-safety decisions are re-derived from its own build-mode/
`@setRuntimeSafety` mechanism, not copied from Rust's.

**Edition**: CWE Top 25 Most Dangerous Software Weaknesses, 2023 (MITRE/CISA).

**Variant rule**: every applicable class requires exactly 2 vulnerable variants, plus 1 negative
sample, unless `needs_3rd_variant = yes`, in which case it requires exactly 3 vulnerable variants.

**Unsafe-boundary rule** (Rust only, `specs/002-rust-corpus/data-model.md`): a class flagged
`requires_unsafe_boundary_negative = yes` MUST additionally include at least one negative sample
whose `unsafe` block is actually sound in context (an explicit, immediately-preceding
bounds/validity check, or — for CWE-416 — a raw pointer never reused after `Box::from_raw`), so a
scanner cannot score well on that class merely by flagging every `unsafe` block. This is in
addition to, not a replacement for, the ordinary negative-sample requirement above, except for
CWE-416 where no ordinary-negative shape is meaningfully distinct (safe Rust cannot express a
use-after-free at all).

**Safety-boundary rule** (Zig only, `specs/003-zig-corpus/data-model.md`): a class flagged
`requires_safety_boundary_negative = yes` MUST additionally include at least one negative sample
using the same safety-disabling construct (`@setRuntimeSafety(false)`, `@ptrCast`, or
`@ptrFromInt`) in a way that is actually sound in context, so a scanner cannot score well on that
class merely by flagging every occurrence of the construct. Unlike Rust's rule, this set is
**not** the same five-to-seven classes by default — Zig's `false` classes (CWE-416, CWE-190,
CWE-362) involve no such construct at all, so there is nothing for a naive scanner to over-flag
and no boundary sample to construct; forcing one onto these classes would misrepresent Zig's
actual mechanism.

| CWE | Slug | Name | Java | Go | Python | Rust | Zig | needs_3rd_variant | requires_unsafe_boundary_negative (Rust) | requires_safety_boundary_negative (Zig) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | Out-of-bounds Write | omitted | omitted | omitted | yes | yes | no | yes | yes | Java/Go/Python: no idiomatic equivalent in memory-managed runtimes. Rust: included via `unsafe` raw-pointer writes past bounds. Zig: included via `@setRuntimeSafety(false)` disabling bounds checking around a slice/pointer write past bounds — a different mechanism (an explicit per-scope toggle, not an ownership-enforced keyword) reaching the same real unsoundness. |
| CWE-079 | cross-site-scripting | Cross-Site Scripting | yes | yes | yes | yes | yes | yes | no | no | |
| CWE-089 | sql-injection | SQL Injection | yes | yes | yes | yes | yes | yes | no | no | |
| CWE-416 | use-after-free | Use After Free | omitted | omitted | omitted | yes | yes | no | yes | **no** | Java/Go/Python: garbage-collected; class doesn't apply. Rust: included via `unsafe` `Box::into_raw`/`Box::from_raw` reuse — needs an Unsafe-Boundary Negative since accessing a raw pointer at all requires `unsafe`. Zig: included via an ordinary `allocator.destroy`/`allocator.free` call followed by a further dereference — no ownership system prevents this, but also **no safety-check toggle or special builtin is involved at all**, so there is no over-flagging risk to guard against and no Safety-Boundary Negative is needed (independently re-derived, not copied from Rust's `yes`). |
| CWE-078 | os-command-injection | OS Command Injection | yes | yes | yes | yes | yes | yes | no | no | |
| CWE-020 | improper-input-validation | Improper Input Validation | yes | yes | yes | yes | yes | no | no | no | |
| CWE-125 | out-of-bounds-read | Out-of-bounds Read | omitted | omitted | omitted | yes | yes | no | yes | yes | Java/Go/Python: bounds-checked collections throw/panic. Rust: included via `unsafe` raw-pointer read past bounds. Zig: included via `@setRuntimeSafety(false)` disabling bounds checking around a slice/pointer read past bounds — mirrors CWE-787's Zig reasoning. |
| CWE-022 | path-traversal | Path Traversal | yes | yes | yes | yes | yes | no | no | no | |
| CWE-352 | csrf | Cross-Site Request Forgery | yes | yes | yes | yes | yes | no | no | no | |
| CWE-434 | unrestricted-file-upload | Unrestricted Upload of File with Dangerous Type | yes | yes | yes | yes | yes | no | no | no | |
| CWE-862 | missing-authorization | Missing Authorization | yes | yes | yes | yes | yes | no | no | no | |
| CWE-476 | null-pointer-dereference | NULL Pointer Dereference | yes | yes | omitted | yes | yes | no | yes | yes | Python: not a canonical SAST-rule target. Rust: included via `unsafe` raw-pointer null dereference, following Java/Go's precedent. Zig: included, following Java/Go's precedent independently — `@setRuntimeSafety(false)` around an optional `.?` unwrap on a value that can be `null` turns a safe panic into undefined behavior, a real, idiomatic Zig null-dereference shape distinct from Rust's raw-pointer mechanism. |
| CWE-287 | improper-authentication | Improper Authentication | yes | yes | yes | yes | yes | no | no | no | |
| CWE-190 | integer-overflow | Integer Overflow or Wraparound | yes | yes | omitted | yes | yes | no | no | **no** | Python: arbitrary-precision ints; doesn't apply. Rust: included via release-mode default wraparound, following Java/Go's precedent. Zig: included, following Java/Go's precedent independently — Zig's wrapping operators (`+%`, `-%`, `*%`) always wrap on overflow regardless of build mode, an even more direct, build-mode-*independent* shape than Rust's; no `@setRuntimeSafety` or other toggle is involved, so no Safety-Boundary Negative applies. |
| CWE-502 | deserialization-of-untrusted-data | Deserialization of Untrusted Data | yes | yes | yes | yes | yes | no | yes | yes | Rust: stdlib-only via `unsafe` transmute/`ptr::read`, avoiding a third-party crate dependency. Zig: independently reaches the same conclusion via `@ptrCast`/`@alignCast` reinterpreting untrusted bytes as a typed value with no length/alignment validation, also stdlib-only, also avoiding Zig's package manager — a different builtin, the same underlying anti-pattern (raw-memory reinterpretation of untrusted input). |
| CWE-077 | command-injection-general | Command Injection (general) | omitted | omitted | omitted | omitted | omitted | — | — | — | Subsumed by CWE-078's OS-command-injection samples in this corpus, for every language; not duplicated separately. |
| CWE-119 | memory-buffer-bounds | Improper Restriction of Operations within Memory Buffer Bounds | omitted | omitted | omitted | omitted | omitted | — | — | — | Parent category of CWE-787/CWE-125. Explicitly reconsidered for both Rust and Zig (not defaulted) and still omitted in both: once CWE-787 and CWE-125 are included, a third, separate sample would duplicate the same underlying operations without adding distinguishable coverage — the same subsumption reasoning as CWE-077, confirmed independently for each language's own mechanism. |
| CWE-798 | hardcoded-credentials | Use of Hard-coded Credentials | yes | yes | yes | yes | yes | no | no | no | |
| CWE-918 | ssrf | Server-Side Request Forgery | yes | yes | yes | yes | yes | no | no | no | Zig: `std.net.tcpConnectToHost` gives a real, stdlib-provided TCP client sink, cleaner than Rust's raw `TcpStream` equivalent. |
| CWE-306 | missing-authentication-critical-function | Missing Authentication for Critical Function | yes | yes | yes | yes | yes | no | no | no | |
| CWE-362 | race-condition | Race Condition (Concurrent Execution, Improper Synchronization) | yes | yes | omitted | yes | yes | no | yes | **no** | Python: no canonical static-analysis rule for this. Rust: included via `unsafe`-scoped `static mut` shared across threads — needs an Unsafe-Boundary Negative since `static mut` access itself requires `unsafe` regardless of context. Zig: included, following Java/Go's precedent independently — an ordinary shared `var` mutated from multiple `std.Thread.spawn` closures with no `Mutex` is already a real data race, with **no safety toggle or special builtin involved at all** (Zig has no `Send`/`Sync`-equivalent ownership system, but also no marker requiring special access syntax), so no Safety-Boundary Negative applies — the second case (with CWE-416) where Zig's mechanism genuinely differs from Rust's, not just in spelling. |
| CWE-269 | improper-privilege-management | Improper Privilege Management | yes | yes | yes | yes | yes | no | no | no | |
| CWE-094 | code-injection | Code Injection | yes | yes | yes | yes | yes | no | yes | yes | Rust: `unsafe` function-pointer transmutation, `std` having no `eval` equivalent. Zig: independently reaches the same conclusion via `@ptrFromInt` reinterpreting an attacker-influenced address as a function pointer and calling it — a different builtin, the same "no dynamic-interpreter primitive in the standard library" motivation and the same memory-unsafe-arbitrary-code-execution severity. |
| CWE-863 | incorrect-authorization | Incorrect Authorization | yes | yes | yes | yes | yes | no | no | no | |
| CWE-276 | incorrect-default-permissions | Incorrect Default Permissions | yes | yes | yes | yes | yes | no | no | no | Zig: `std.posix.fchmod`, mirroring Rust's `std::os::unix::fs::PermissionsExt` shape. |

**Totals**: Java 20 applicable classes, Go 20, Python 17, Rust 23, **Zig 23** (120 total across
five languages). Three CWEs are flagged `needs_3rd_variant: yes` — CWE-079, CWE-089, CWE-078 —
each applicable in all five languages. Seven classes are flagged
`requires_unsafe_boundary_negative: yes` for Rust — CWE-787, CWE-125, CWE-416, CWE-476, CWE-362,
CWE-502, CWE-094. Only **five** classes are flagged `requires_safety_boundary_negative: yes` for
Zig — CWE-787, CWE-125, CWE-476, CWE-502, CWE-094 — a narrower set than Rust's by design: Zig's
CWE-416 and CWE-362 vulnerable shapes involve no safety-check toggle or special builtin at all, so
there is nothing for a naive scanner to over-flag and no boundary sample to construct for them
(see the Safety-boundary rule above and each row's Notes).
