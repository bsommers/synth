# Corpus Taxonomy

Authoritative source for which CWE Top 25 classes apply to which language, how many vulnerable
variants each class requires, and why any class is omitted for a language. Every
`corpus/<language>/cwe-<id>-<slug>/` directory name and variant count derives from this table.
See [research.md #1](../specs/001-java-go-python-corpus/research.md) (taxonomy edition) and
[research.md #4](../specs/001-java-go-python-corpus/research.md) (variant strategy) for Java/Go/
Python; see [specs/002-rust-corpus/research.md](../specs/002-rust-corpus/research.md) (§4, §6,
§7, §8) for how every Rust decision below was reached; see
[specs/003-zig-corpus/research.md](../specs/003-zig-corpus/research.md) (§5, §6, §7, §8) for how
every Zig decision below was reached **independently** of Rust's; and see
[specs/004-c-corpus/research.md](../specs/004-c-corpus/research.md) (§5, §6, §7, §8) for how every
C decision below was reached independently of **both** — C has no `unsafe` keyword, no ownership
system, and no runtime safety checks or toggle, so its memory-safety decisions are re-derived from
the fact that memory unsafety in C is ungated and always available; and see
[specs/008-cpp-corpus/research.md](../specs/008-cpp-corpus/research.md) (§1, §2, §3) for how C++'s
hybrid paradigm pairs raw pointer arithmetic with modern RAII and smart pointer encapsulation.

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

**Dangerous-function rule** (C only, `specs/004-c-corpus/data-model.md`): C has **no syntactic
danger marker at all** — no `unsafe` keyword, no safety toggle, no build mode that makes it safe.
`buf[i] = x` is the same syntax whether `i` is bounds-checked or attacker-controlled, so neither
rule above has anything to attach to. What survives is the *purpose*, not the mechanism: the cheap
heuristic a real C scanner actually uses is the **banned-function list** (flawfinder, RATS,
cppcheck, CERT C, Microsoft SDL `banned.h`), where a sound `strcpy` into a provably-large-enough
destination is indistinguishable *by name alone* from an overflowing one. A class flagged
`requires_dangerous_function_negative = yes` MUST therefore additionally include at least one
negative sample that **still calls the flagged function** — `strcpy`, `memcpy`, `strlen`, or
`system` — in a way that is provably sound in context. A negative sample that merely *avoids* the
call does not satisfy this rule, because it fails to exercise the by-name over-flagging axis at
all. C's set is keyed to a library-call name, not to any language construct, and is derived
independently: it is the narrowest of the three (4 classes) and is **not a subset of either**
other set.

**RAII-discipline rule** (C++ only, `specs/008-cpp-corpus/data-model.md`): C++ blends low-level
pointer operations with high-level RAII abstractions (`std::unique_ptr`, `std::shared_ptr`, custom
destructors, Rule of 5 resource management). Linters and naive static analyzers frequently flag
any manual resource deallocation (`delete`), raw pointer, or unmanaged buffer operation on sight.
A class flagged `requires_raii_discipline_negative = yes` MUST additionally include at least one
negative sample where raw memory or resource handles are managed soundly within an RAII wrapper
(ensuring deterministic destruction and eliminating dangling pointers/leaks), testing whether
scanners distinguish sound RAII encapsulation from genuine lifetime violations.

**Prototype-discipline rule** (JavaScript only, `specs/009-javascript-corpus/data-model.md`): JavaScript
operates in an event-driven, garbage-collected dynamic runtime. Naive static analysis tools and
linters frequently flag any dynamic property assignment `obj[key] = val`, `Object.assign()`, or
prototype access as Prototype Pollution or Code Injection. A class flagged
`requires_js_prototype_discipline_negative = yes` MUST additionally include at least one negative
sample demonstrating sound dynamic property access or object manipulation (using `Object.create(null)`,
`Map`, key allowlists, or defensive `hasOwnProperty` checks), penalizing scanners that flag dynamic
object manipulation by name or syntax alone.

**Flow-bearing rule** (all languages, `specs/005-interprocedural-depth/data-model.md`): a class
flagged `is_flow_bearing = true` is one whose flaw is an **untrusted source reaching a dangerous
sink**. Only these classes are eligible for *depth samples* — inter-procedural and cross-file
variants, where source and sink are separated by at least one function or file boundary — because
lengthening a call chain only adds discriminating power when there is a flow to follow. A class
flagged `false` has no source-to-sink path to lengthen: its flaw is a **missing check** (CWE-352,
CWE-862, CWE-476, CWE-287, CWE-306, CWE-863), a **hardcoded constant** (CWE-798, CWE-276), an
**ordering error** (CWE-269), a **temporal lifetime error** (CWE-416), or a **synchronization
error** (CWE-362). Wrapping such a flaw in extra functions would add reading burden without adding
signal — the same "added mass is not added signal" reasoning that keeps CWE-119 subsumed.

Unlike the four boundary flags above, this column is deliberately **language-independent**: whether
a weakness consists of a data flow is a property of the weakness itself, not of any one language's
expression of it. CWE-089 is a flow in every language and CWE-798 is a constant in every language,
so one column is recorded rather than seven that would always agree.

CWE-434 is the borderline call and is flagged `true`: the uploaded filename genuinely flows from an
untrusted source to a filesystem sink, and the missing extension check sits on that path.

**Depth-sample coverage** (`specs/005-interprocedural-depth/`, `specs/006-depth-all-languages/`): a
class is eligible for depth samples in a given language when it is both applicable to that language
and `is_flow_bearing`. Eligibility is therefore *derived* from the columns above, never recorded
separately — Java 10 classes, Go 10, Python 9 (no CWE-190), Javascript 9 (no CWE-190), Rust 12, Zig 12,
C 12, Cpp 12 (Rust/Zig/C/Cpp add CWE-787 and CWE-125). Three of these are **operator sinks**, where the
dangerous operation is a language operator rather than a library call: CWE-787 and CWE-125 (an unchecked
indexed access) and CWE-190 (an overflowing arithmetic expression). They are the corpus's sharpest
depth samples, because a name-based scanner has nothing to match on — `readings[index] = value` is
textually identical to every safe array write in the program, so a scanner either follows the flow or
scores zero.

| CWE | Slug | Name | Java | Go | Python | Rust | Zig | C | Cpp | Javascript | needs_3rd_variant | is_flow_bearing | requires_unsafe_boundary_negative (Rust) | requires_safety_boundary_negative (Zig) | requires_dangerous_function_negative (C) | requires_raii_discipline_negative (Cpp) | requires_js_prototype_discipline_negative (JS) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | Out-of-bounds Write | omitted | omitted | omitted | yes | yes | yes | yes | omitted | no | true | yes | yes | yes | yes | no | Java/Go/Python/JS: no idiomatic equivalent in memory-managed runtimes. Rust: included via `unsafe` raw-pointer writes past bounds. Zig: included via `@setRuntimeSafety(false)` disabling bounds checking around a slice/pointer write. C: included as the canonical setting for this class, with the two shapes deliberately split across variants — an unchecked indexed write (no flaggable call) and an unbounded `strcpy` into an undersized destination (flaggable by name), which is what keeps CWE-119 subsumed rather than separate. C++: unchecked buffer indexing and pointer arithmetic vs sound RAII buffer wrapper with bounds enforcement. |
| CWE-079 | cross-site-scripting | Cross-Site Scripting | yes | yes | yes | yes | yes | yes | yes | yes | yes | true | no | no | no | no | yes | C/C++: uses correctly-bounded formatting/escaping so the flaw is unambiguously the missing escaping, never an incidental buffer issue. JS: template and DOM XSS vs entity-encoded / safe textContent negative. |
| CWE-089 | sql-injection | SQL Injection | yes | yes | yes | yes | yes | yes | yes | yes | yes | true | no | no | no | no | no | C/C++: same parameterized/escaping discipline as other languages. |
| CWE-416 | use-after-free | Use After Free | omitted | omitted | omitted | yes | yes | yes | yes | omitted | no | **false** | yes | **no** | **no** | **yes** | no | Java/Go/Python/JS: garbage-collected; class doesn't apply. Rust: `unsafe` `Box::into_raw`/`from_raw` reuse — needs an Unsafe-Boundary Negative since raw-pointer access requires `unsafe`. Zig: ordinary `allocator.destroy`/`free` then dereference — no safety toggle involved, so no boundary sample. C: `free(p)` then `*p` — reaches Zig's same `no` for a **different reason**: the only call involved is `free`, which no banned-function list contains and no scanner could flag wholesale. C++: included via raw `delete` or dangling reference dereference; flagged **`yes`** for RAII discipline because `std::unique_ptr` and Rule-of-5 encapsulation provide deterministic lifetime management distinguishing sound resource management from lifetime bugs. |
| CWE-078 | os-command-injection | OS Command Injection | yes | yes | yes | yes | yes | yes | yes | yes | yes | true | no | no | **yes** | no | no | C is the **only** language flagging this class for boundary discipline (`system` banned-by-name). C++/JS use argument arrays or child_process encapsulation. |
| CWE-020 | improper-input-validation | Improper Input Validation | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | yes | JS: unanchored regex vs prototype-less safe dictionary schema validator. |
| CWE-125 | out-of-bounds-read | Out-of-bounds Read | omitted | omitted | omitted | yes | yes | yes | yes | omitted | no | true | yes | yes | yes | yes | no | Java/Go/Python/JS: bounds-checked collections throw/panic/undefined. Rust: `unsafe` raw-pointer read past bounds. Zig: `@setRuntimeSafety(false)` around a read. C: unchecked indexed read and `memcpy`/`strlen` past bounds. C++: raw buffer index / unchecked view read vs RAII container with bounds validation. |
| CWE-022 | path-traversal | Path Traversal | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | yes | C/C++: unvalidated concatenated filesystem path without canonicalization. JS: unvalidated path vs prototype-safe allowlist dictionary. |
| CWE-352 | csrf | Cross-Site Request Forgery | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-434 | unrestricted-file-upload | Unrestricted Upload of File with Dangerous Type | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | no |  |
| CWE-862 | missing-authorization | Missing Authorization | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-476 | null-pointer-dereference | NULL Pointer Dereference | yes | yes | omitted | yes | yes | yes | yes | omitted | no | **false** | yes | yes | **no** | **yes** | no | Python/JS: not a canonical SAST-rule target (runtime TypeError/AttributeError). Rust: `unsafe` raw-pointer null dereference. Zig: `@setRuntimeSafety(false)` around a `.?` unwrap. C: unchecked `malloc` dereference (flagged `no`). C++: unchecked raw pointer / `dynamic_cast` dereference; flagged **`yes`** because RAII smart pointers and nullable wrappers enforce checked access. |
| CWE-287 | improper-authentication | Improper Authentication | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-190 | integer-overflow | Integer Overflow or Wraparound | yes | yes | omitted | yes | yes | yes | yes | omitted | no | true | no | **no** | no | no | no | Python/JS: arbitrary-precision ints / double precision floats. Rust: release-mode default wraparound. Zig: wrapping operators (`+%`/`*%`). C/C++: unsigned allocation-size wraparound with defined behavior. |
| CWE-502 | deserialization-of-untrusted-data | Deserialization of Untrusted Data | yes | yes | yes | yes | yes | yes | yes | yes | no | true | yes | yes | yes | yes | yes | Rust: `unsafe` transmute. Zig: `@ptrCast`/`@alignCast`. C: `memcpy` into struct. C++: raw memory reinterpretation vs RAII-managed deserializer with strict bounds checking. JS: node-serialize / unchecked prototype pollution vs safe recursive merge with prototype protection. |
| CWE-077 | command-injection-general | Command Injection (general) | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | — | — | — | — | — | — | — | Subsumed by CWE-078's OS-command-injection samples in this corpus, for every language; not duplicated separately. |
| CWE-119 | memory-buffer-bounds | Improper Restriction of Operations within Memory Buffer Bounds | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | — | — | — | — | — | — | — | Parent category of CWE-787/CWE-125. Subsumed by CWE-787/125. |
| CWE-798 | hardcoded-credentials | Use of Hard-coded Credentials | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-918 | ssrf | Server-Side Request Forgery | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | no |  |
| CWE-306 | missing-authentication-critical-function | Missing Authentication for Critical Function | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-362 | race-condition | Race Condition (Concurrent Execution, Improper Synchronization) | yes | yes | omitted | yes | yes | yes | yes | omitted | no | **false** | yes | **no** | **no** | no | no | Python/JS: single-threaded event loop. Rust: `unsafe` `static mut`. Zig/C: shared memory across threads. C++: shared state across `std::thread` without `std::mutex` synchronization. |
| CWE-269 | improper-privilege-management | Improper Privilege Management | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-094 | code-injection | Code Injection | yes | yes | yes | yes | yes | yes | yes | yes | no | true | yes | yes | **no** | no | yes | Rust: `unsafe` fn pointer. Zig: `@ptrFromInt`. C/C++: function pointer cast / invocation from untrusted offset. JS: eval/Function vs safe prototype-less dispatch dictionary. |
| CWE-863 | incorrect-authorization | Incorrect Authorization | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |
| CWE-276 | incorrect-default-permissions | Incorrect Default Permissions | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no |  |

**Totals**: Java 20 applicable classes, Go 20, Python 17, Rust 23, Zig 23, C 23, Cpp 23, **Javascript 17** (183 total
across eight languages). Three CWEs are flagged `needs_3rd_variant: yes` — CWE-079, CWE-089, CWE-078
— each applicable in all eight languages.

The five per-language boundary sets reflect each language's distinct safety model:

| | Rust (`unsafe` keyword) | Zig (`@setRuntimeSafety`) | C (banned function) | C++ (RAII encapsulation) | JavaScript (Prototype discipline) |
|---|---|---|---|---|---|
| **Classes flagged** | CWE-787, 125, 416, 476, 362, 502, 094 | CWE-787, 125, 476, 502, 094 | CWE-787, 125, 502, **078** | CWE-787, 125, 416, 476, 502 | CWE-020, 022, 079, 094, 502 |
| **Size** | 7 | 5 | **4** | **5** | **5** |

JavaScript's set comprises {CWE-020, CWE-022, CWE-079, CWE-094, CWE-502}, directly penalizing linters and scanners
that flag dynamic object manipulation, property access, or template rendering without analyzing prototype isolation.

