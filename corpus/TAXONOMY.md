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
the fact that memory unsafety in C is ungated and always available.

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

Unlike the three boundary flags above, this column is deliberately **language-independent**: whether
a weakness consists of a data flow is a property of the weakness itself, not of any one language's
expression of it. CWE-089 is a flow in every language and CWE-798 is a constant in every language,
so one column is recorded rather than six that would always agree.

CWE-434 is the borderline call and is flagged `true`: the uploaded filename genuinely flows from an
untrusted source to a filesystem sink, and the missing extension check sits on that path.

**Depth-sample coverage** (`specs/005-interprocedural-depth/`, `specs/006-depth-all-languages/`): a
class is eligible for depth samples in a given language when it is both applicable to that language
and `is_flow_bearing`. Eligibility is therefore *derived* from the columns above, never recorded
separately — Java 10 classes, Go 10, Python 9 (no CWE-190), Rust 12, Zig 12, C 12 (Rust/Zig/C add
CWE-787 and CWE-125). Three of these are **operator sinks**, where the dangerous operation is a
language operator rather than a library call: CWE-787 and CWE-125 (an unchecked indexed access) and
CWE-190 (an overflowing arithmetic expression). They are the corpus's sharpest depth samples, because
a name-based scanner has nothing to match on — `readings[index] = value` is textually identical to
every safe array write in the program, so a scanner either follows the flow or scores zero.

| CWE | Slug | Name | Java | Go | Python | Rust | Zig | C | needs_3rd_variant | is_flow_bearing | requires_unsafe_boundary_negative (Rust) | requires_safety_boundary_negative (Zig) | requires_dangerous_function_negative (C) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | Out-of-bounds Write | omitted | omitted | omitted | yes | yes | yes | no | true | yes | yes | yes | Java/Go/Python: no idiomatic equivalent in memory-managed runtimes. Rust: included via `unsafe` raw-pointer writes past bounds. Zig: included via `@setRuntimeSafety(false)` disabling bounds checking around a slice/pointer write. C: included as the canonical setting for this class, with the two shapes deliberately split across variants — an unchecked indexed write (no flaggable call) and an unbounded `strcpy` into an undersized destination (flaggable by name), which is what keeps CWE-119 subsumed rather than separate. |
| CWE-079 | cross-site-scripting | Cross-Site Scripting | yes | yes | yes | yes | yes | yes | yes | true | no | no | no | C: uses correctly-bounded `snprintf` so the flaw is unambiguously the missing escaping, never an incidental buffer issue that would conflate this class with CWE-787. |
| CWE-089 | sql-injection | SQL Injection | yes | yes | yes | yes | yes | yes | yes | true | no | no | no | C: same correctly-bounded `snprintf` discipline as CWE-079. |
| CWE-416 | use-after-free | Use After Free | omitted | omitted | omitted | yes | yes | yes | no | **false** | yes | **no** | **no** | Java/Go/Python: garbage-collected; class doesn't apply. Rust: `unsafe` `Box::into_raw`/`from_raw` reuse — needs an Unsafe-Boundary Negative since raw-pointer access requires `unsafe`. Zig: ordinary `allocator.destroy`/`free` then dereference — no safety toggle involved, so no boundary sample. C: `free(p)` then `*p` — reaches Zig's same `no` for a **different reason**: the only call involved is `free`, which no banned-function list contains and no scanner could flag wholesale, since every correct C program calls it. The danger is the temporal sequence, which no name-based heuristic can see. |
| CWE-078 | os-command-injection | OS Command Injection | yes | yes | yes | yes | yes | yes | yes | true | no | no | **yes** | C is the **only** language flagging this class for boundary discipline. Its sink is `system()`/`popen()`, and `system` is on every real C banned-function list (flawfinder, CERT C, SDL `banned.h`) — so `system("ls -la /var/log")` with a fully literal argument is sound yet flagged on sight, exactly the finding C developers routinely dismiss when triaging. Rust's `std::process::Command` and Zig's `std.process.Child` are ordinary APIs no tool bans by name, hence `no` for both. |
| CWE-020 | improper-input-validation | Improper Input Validation | yes | yes | yes | yes | yes | yes | no | true | no | no | no |  |
| CWE-125 | out-of-bounds-read | Out-of-bounds Read | omitted | omitted | omitted | yes | yes | yes | no | true | yes | yes | yes | Java/Go/Python: bounds-checked collections throw/panic. Rust: `unsafe` raw-pointer read past bounds. Zig: `@setRuntimeSafety(false)` around a read. C: mirrors CWE-787's two-shape split — an unchecked indexed read (no flaggable call) and a `memcpy`/`strlen` reading past the source's bounds (flaggable by name). |
| CWE-022 | path-traversal | Path Traversal | yes | yes | yes | yes | yes | yes | no | true | no | no | no | C: `fopen` on an unvalidated concatenated path. `fopen` is a real sink but not a banned-by-name function — no tool flags every `fopen` — so no boundary sample applies. |
| CWE-352 | csrf | Cross-Site Request Forgery | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-434 | unrestricted-file-upload | Unrestricted Upload of File with Dangerous Type | yes | yes | yes | yes | yes | yes | no | true | no | no | no |  |
| CWE-862 | missing-authorization | Missing Authorization | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-476 | null-pointer-dereference | NULL Pointer Dereference | yes | yes | omitted | yes | yes | yes | no | **false** | yes | yes | **no** | Python: not a canonical SAST-rule target. Rust: `unsafe` raw-pointer null dereference. Zig: `@setRuntimeSafety(false)` around a `.?` unwrap. C: included via the classic unchecked-`malloc` dereference — but flagged **`no`**, diverging from **both** predecessors, because in C `return *p;` on a possibly-NULL `p` requires no keyword, no toggle, and no flaggable call (`malloc` is no more bannable than `free`). There is simply nothing for a name-based scanner to over-flag. |
| CWE-287 | improper-authentication | Improper Authentication | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-190 | integer-overflow | Integer Overflow or Wraparound | yes | yes | omitted | yes | yes | yes | no | true | no | **no** | no | Python: arbitrary-precision ints. Rust: release-mode default wraparound. Zig: wrapping operators (`+%`/`*%`), build-mode-independent. C: the classic allocation-size overflow, using **unsigned** arithmetic whose wraparound the standard defines — never signed overflow, which is undefined behavior a compiler may optimize away entirely. This is the one boundary verdict that converges across Rust, Zig, and C for genuinely the *same* reason: it is arithmetic, with no marker and no call to flag. |
| CWE-502 | deserialization-of-untrusted-data | Deserialization of Untrusted Data | yes | yes | yes | yes | yes | yes | no | true | yes | yes | yes | Rust: stdlib-only via `unsafe` transmute/`ptr::read`. Zig: `@ptrCast`/`@alignCast` reinterpretation. C: `memcpy` of untrusted bytes into a typed struct with no length validation. The one class all three flag `yes` — though the greppable thing differs each time (`unsafe`, `@ptrCast`, `memcpy`), which is precisely why the three flags are separate columns rather than one shared one. |
| CWE-077 | command-injection-general | Command Injection (general) | omitted | omitted | omitted | omitted | omitted | omitted | — | — | — | — | — | Subsumed by CWE-078's OS-command-injection samples in this corpus, for every language; not duplicated separately. |
| CWE-119 | memory-buffer-bounds | Improper Restriction of Operations within Memory Buffer Bounds | omitted | omitted | omitted | omitted | omitted | omitted | — | — | — | — | — | Parent category of CWE-787/CWE-125. Explicitly reconsidered for Rust, Zig, **and C** (not defaulted) and still omitted in all three. Rust/Zig rested on outcome-subsumption alone. C had a real counter-argument to defeat — its unbounded-library-function family (`strcpy`/`strcat`/`sprintf`) has no counterpart in either predecessor and looked like a distinguishable third shape. It still loses, for four C-specific reasons: (1) every concrete instance still lands as an out-of-bounds write or read, so there is no third outcome for a gold finding to point at; (2) mechanism variety is what the *variant* system already expresses — CWE-787/CWE-125 each carry the indexed shape and the unbounded-copy shape as their two variants; (3) its one genuinely novel property, being flaggable by name, is exactly what the Dangerous-Function rule measures, so promoting it would double-count that distinction; and (4) a single `strcpy` line cannot carry both a CWE-119 and a CWE-787 marker without breaking the one-marker-per-sample gold contract and making scoring ambiguous. |
| CWE-798 | hardcoded-credentials | Use of Hard-coded Credentials | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-918 | ssrf | Server-Side Request Forgery | yes | yes | yes | yes | yes | yes | no | true | no | no | no | Zig: `std.net.tcpConnectToHost`. C: `gethostbyname`/`connect` — real sinks, not banned-by-name functions. |
| CWE-306 | missing-authentication-critical-function | Missing Authentication for Critical Function | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-362 | race-condition | Race Condition (Concurrent Execution, Improper Synchronization) | yes | yes | omitted | yes | yes | yes | no | **false** | yes | **no** | **no** | Python: no canonical static-analysis rule. Rust: `unsafe`-scoped `static mut` across threads — needs a boundary negative since `static mut` access requires `unsafe`. Zig: ordinary shared `var` across threads, no toggle involved. C: check-then-act on an unguarded shared global across `pthread_create` threads — matches Zig's `no` for C's **own** reason: `pthread_create`/`pthread_mutex_lock` are ordinary concurrency primitives no tool bans by name, so nothing here is name-flaggable. |
| CWE-269 | improper-privilege-management | Improper Privilege Management | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-094 | code-injection | Code Injection | yes | yes | yes | yes | yes | yes | no | true | yes | yes | **no** | Rust: `unsafe` function-pointer transmutation. Zig: `@ptrFromInt`. C: a bare cast of an attacker-influenced integer to a function pointer, then call — `std` has no `eval` in any of the three. Flagged **`no`**, diverging from **both** predecessors, because C's shape is a plain *cast*: a language construct containing no function call at all, and casts are far too common to serve as any scanner's heuristic. (A `dlopen`/`dlsym` shape would have been name-flaggable and flipped this to `yes`; it was rejected because `dlopen` is POSIX, not ISO C, violating the standard-library-only constraint. Recorded because it is the one place C's `no` was close.) |
| CWE-863 | incorrect-authorization | Incorrect Authorization | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no |  |
| CWE-276 | incorrect-default-permissions | Incorrect Default Permissions | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | Zig: `std.posix.fchmod`. C: `chmod`/`fchmod` — a correctness issue, not a banned-by-name call. |

**Totals**: Java 20 applicable classes, Go 20, Python 17, Rust 23, Zig 23, **C 23** (143 total
across six languages). Three CWEs are flagged `needs_3rd_variant: yes` — CWE-079, CWE-089, CWE-078
— each applicable in all six languages.

The three per-language boundary sets are **three different sets of three different sizes**,
because the three languages gate danger through three structurally different things — a keyword
region, a safety toggle, and a call name:

| | Rust (`unsafe` keyword) | Zig (`@setRuntimeSafety`) | C (banned function) |
|---|---|---|---|---|
| **Classes flagged** | CWE-787, 125, 416, 476, 362, 502, 094 | CWE-787, 125, 476, 502, 094 | CWE-787, 125, 502, **078** |
| **Size** | 7 | 5 | **4** |

C's set is the narrowest and is **not a subset of either** other set. Two asymmetries are
load-bearing and deliberate: it **adds** CWE-078, which neither predecessor flags (`system` is
universally banned by name; `std::process::Command` and `std.process.Child` are not), and it
**drops** CWE-476 and CWE-094, which *both* predecessors flag (in C a possibly-NULL dereference
and a function-pointer cast need no keyword, no toggle, and no flaggable call). The stable core
across all three is {CWE-787, CWE-125, CWE-502} — the classes where every language routes danger
through *something* a grep can find. Do not "harmonize" these sets; the differences are the
finding.
