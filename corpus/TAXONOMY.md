# Corpus Taxonomy

Authoritative source for which CWE Top 25 classes apply to which language, how many vulnerable
variants each class requires, and why any class is omitted for a language. Every
`corpus/<language>/cwe-<id>-<slug>/` directory name and variant count derives from this table.
See [research.md #1](../specs/001-java-go-python-corpus/research.md) (taxonomy edition) and
[research.md #4](../specs/001-java-go-python-corpus/research.md) (variant strategy) for Java/Go/
Python; see [specs/002-rust-corpus/research.md](../specs/002-rust-corpus/research.md) (§4, §6,
§7, §8) for how every Rust decision below was reached.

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

| CWE | Slug | Name | Java | Go | Python | Rust | needs_3rd_variant | requires_unsafe_boundary_negative (Rust) | Notes |
|---|---|---|---|---|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | Out-of-bounds Write | omitted | omitted | omitted | yes | no | yes | Java/Go/Python: no idiomatic equivalent in memory-managed runtimes; bounds violations throw/panic rather than corrupt memory. Rust: included — `unsafe` raw-pointer writes past a slice/allocation's bounds are a real, documented unsoundness (the Rustonomicon's own canonical out-of-bounds example), unlike any memory-managed language above. |
| CWE-079 | cross-site-scripting | Cross-Site Scripting | yes | yes | yes | yes | yes | no | |
| CWE-089 | sql-injection | SQL Injection | yes | yes | yes | yes | yes | no | |
| CWE-416 | use-after-free | Use After Free | omitted | omitted | omitted | yes | no | yes | Java/Go/Python: garbage-collected languages have no manual free; class doesn't apply. Rust: included — `Box::into_raw` followed by `Box::from_raw` (which frees on drop) followed by a further dereference of the original raw pointer is a real use-after-free shape unique to manual `unsafe` pointer management; safe Rust's ownership model makes this a compile error, so there is no ordinary-negative equivalent, only an Unsafe-Boundary one. |
| CWE-078 | os-command-injection | OS Command Injection | yes | yes | yes | yes | yes | no | |
| CWE-020 | improper-input-validation | Improper Input Validation | yes | yes | yes | yes | no | no | |
| CWE-125 | out-of-bounds-read | Out-of-bounds Read | omitted | omitted | omitted | yes | no | yes | Java/Go/Python: bounds-checked collections throw/panic rather than allow an OOB read. Rust: included — mirrors CWE-787's reasoning for a read via `unsafe { *p.add(idx) }` past bounds. |
| CWE-022 | path-traversal | Path Traversal | yes | yes | yes | yes | no | no | |
| CWE-352 | csrf | Cross-Site Request Forgery | yes | yes | yes | yes | no | no | |
| CWE-434 | unrestricted-file-upload | Unrestricted Upload of File with Dangerous Type | yes | yes | yes | yes | no | no | |
| CWE-862 | missing-authorization | Missing Authorization | yes | yes | yes | yes | no | no | |
| CWE-476 | null-pointer-dereference | NULL Pointer Dereference | yes | yes | omitted | yes | no | yes | Python: `None`-attribute errors aren't a canonical SAST-rule target the way Java NPE / Go nil-deref are. Rust: included, following Java/Go's precedent rather than Python's — `unsafe` raw-pointer code can hold and dereference a genuinely null raw pointer (`unsafe { *ptr }`), a real, `clippy`-documented unsoundness distinct from safe Rust's `Option` handling, closer to Java NPE's bar than Python's omission reasoning. |
| CWE-287 | improper-authentication | Improper Authentication | yes | yes | yes | yes | no | no | |
| CWE-190 | integer-overflow | Integer Overflow or Wraparound | yes | yes | omitted | yes | no | no | Python: ints are arbitrary-precision; silent fixed-width wraparound doesn't occur. Rust: included, following Java/Go's precedent — Rust's fixed-width integer arithmetic silently wraps in `--release` builds by default (`overflow-checks = false`), a genuine fixed-width-wraparound shape Python's omission reasoning doesn't speak to. No `unsafe` involved. |
| CWE-502 | deserialization-of-untrusted-data | Deserialization of Untrusted Data | yes | yes | yes | yes | no | yes | Rust: stdlib-only via `unsafe` (`std::mem::transmute`/`std::ptr::read` reinterpreting untrusted bytes as a typed value with no validation), deliberately not a third-party crate dependency (`serde`/`bincode`) — keeps this corpus's existing no-third-party-framework discipline and ties the class into the same `unsafe`-scoped theme as CWE-787/125/416. |
| CWE-077 | command-injection-general | Command Injection (general) | omitted | omitted | omitted | omitted | — | — | Subsumed by CWE-078's OS-command-injection samples in this corpus, for every language including Rust; not duplicated separately. |
| CWE-119 | memory-buffer-bounds | Improper Restriction of Operations within Memory Buffer Bounds | omitted | omitted | omitted | omitted | — | — | Parent category of CWE-787/CWE-125. Explicitly reconsidered for Rust (not defaulted) and still omitted: once CWE-787 and CWE-125 are both included, a third, separate CWE-119 sample would duplicate the same underlying operation shape without adding distinguishable coverage — the same subsumption reasoning as CWE-077, now confirmed to still apply once `unsafe` is in scope. |
| CWE-798 | hardcoded-credentials | Use of Hard-coded Credentials | yes | yes | yes | yes | no | no | |
| CWE-918 | ssrf | Server-Side Request Forgery | yes | yes | yes | yes | no | no | |
| CWE-306 | missing-authentication-critical-function | Missing Authentication for Critical Function | yes | yes | yes | yes | no | no | |
| CWE-362 | race-condition | Race Condition (Concurrent Execution, Improper Synchronization) | yes | yes | omitted | yes | no | yes | Python: no canonical static-analysis rule for this in mainstream Python SAST tools (e.g. Bandit has no such check), unlike Java/Go. Rust: included, following Java/Go's precedent — Rust's ownership/`Send`/`Sync` model prevents most data races at compile time in safe code, but shared mutable state via `unsafe` (e.g. a `static mut` accessed from multiple threads with no synchronization) reintroduces a real, idiomatic data race. |
| CWE-269 | improper-privilege-management | Improper Privilege Management | yes | yes | yes | yes | no | no | |
| CWE-094 | code-injection | Code Injection | yes | yes | yes | yes | no | yes | Rust: `std` has no `eval`/dynamic-interpreter primitive. Included via `unsafe` function-pointer transmutation — reinterpreting attacker-influenced data as a callable function pointer and invoking it — a real, more severe (memory-unsafe arbitrary code execution, not interpreter-level) idiom that keeps this class stdlib-only. |
| CWE-863 | incorrect-authorization | Incorrect Authorization | yes | yes | yes | yes | no | no | |
| CWE-276 | incorrect-default-permissions | Incorrect Default Permissions | yes | yes | yes | yes | no | no | |

**Totals**: Java 20 applicable classes, Go 20, Python 17, **Rust 23** (97 total across four
languages). Three CWEs are flagged `needs_3rd_variant: yes` — CWE-079, CWE-089, CWE-078 — each
applicable in all four languages, so 12 of the 97 class-instances require 3 vulnerable variants;
the remaining 85 require 2. Seven classes are flagged `requires_unsafe_boundary_negative: yes` for
Rust — CWE-787, CWE-125, CWE-416, CWE-476, CWE-362, CWE-502, CWE-094 — each needing at least one
additional negative sample whose `unsafe` block is actually sound in context, per the
unsafe-boundary rule above.
