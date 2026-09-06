# Phase 0 Research: C Synthetic Vulnerability Corpus

Resolves every Technical Context unknown for `plan.md`, and records the reasoning behind each
taxonomy decision written into `corpus/TAXONOMY.md`. Section numbers are referenced from `plan.md`,
`data-model.md`, and `tasks.md`.

The governing constraint throughout: C's decisions are derived from **C's own mechanism**, not
inherited from `002-rust-corpus` or `003-zig-corpus`. Where a C decision coincides with a
predecessor's, §9 records whether it coincides *for the same reason* or for a different one —
because a matching verdict reached by a different route is evidence of independent derivation, not
of copying.

---

## 1. C's safety model differs from both predecessors in kind, not degree

**Decision**: Treat C as a third, structurally distinct point in the series, not as "Zig without the
toggle."

**Rationale**: The three languages gate memory unsafety in three genuinely different ways:

| Language | Safe subset? | What gates danger | Is it greppable? |
|---|---|---|---|
| Rust | Yes — enforced by ownership/borrow-checker | The `unsafe` keyword: a lexical region the programmer must open | Yes — `unsafe` |
| Zig | No | Runtime safety checks, on by build mode, disableable per scope via `@setRuntimeSafety(false)` | Yes — the builtin call |
| **C** | **No** | **Nothing.** Every dereference, index, and buffer operation is unchecked in every build mode | **No — there is no marker** |

Rust and Zig both offer a scanner a *syntactic danger marker*: a token whose presence correlates
with risk. That is precisely what made an Unsafe-Boundary (Rust) or Safety-Boundary (Zig) Negative
Sample meaningful — the naive scanner's heuristic was "flag the marker," and the negative sample
proved the marker alone is not enough.

C offers no such token. `buf[i] = x` is the same syntax whether `i` is bounds-checked or attacker-
controlled. There is no keyword to open, no check to disable, and no build mode that makes C safe.
**A literal transplant of either predecessor's concept therefore has nothing to attach to.**

**Alternatives considered**:
- *Treat C as having an empty boundary set and drop User Story 3 entirely.* Rejected — see §2. The
  concept's **purpose** (prove a cheap syntactic heuristic doesn't score well) survives even though
  its **mechanism** does not, and abandoning it would lose the corpus's most realistic
  false-positive measurement.
- *Use "compiled without `-fsanitize`" or "compiled without `-D_FORTIFY_SOURCE`" as C's toggle.*
  Rejected — those are build flags, never visible in the source. Recording a sample's vulnerability
  as dependent on an unrecorded compilation flag is exactly what `003`'s Edge Cases already ruled
  out, and it would break determinism (Constitution Principle II) at the corpus-content level.

---

## 2. What actually plays the boundary role in C: the banned-function heuristic

**Decision**: C's analog is keyed to a **standard-library call name**, not to a language construct.
The entity is named **Dangerous-Function Negative Sample**, and the per-class flag is
`requires_dangerous_function_negative`.

**Rationale**: Ask the question the predecessors' rule was really asking — *what cheap syntactic
heuristic would let a scanner appear competent on this class without doing any analysis?* For Rust
the answer was "grep `unsafe`"; for Zig, "grep `@setRuntimeSafety(false)`". For C the answer is
neither hypothetical nor exotic: it is **the banned-function list**, and it is what shipping C
tooling actually implements —

- **flawfinder** ships a built-in ruleset keyed almost entirely on function names (`strcpy`,
  `strcat`, `sprintf`, `gets`, `system`, `memcpy`, `alloca`, …).
- **RATS** is likewise a name-and-pattern matcher over a vulnerability database.
- **cppcheck** and the **CERT C** / **MISRA** rule families carry dedicated banned- or
  restricted-function rules.
- Microsoft's SDL `banned.h` is literally a header that `#define`s the banned functions to compile
  errors.

Critically, the false positive is real and common: `strcpy(dest, "literal")` into a destination
whose size is known at compile time to exceed the literal is **sound**, and indistinguishable *by
name alone* from an overflowing `strcpy(dest, attacker_input)`. Every C developer who has triaged a
flawfinder report has hand-waved through exactly this class of finding.

This makes C's boundary axis **more** realistic than either predecessor's, not less: "a scanner that
flags every `unsafe` block" is a thought experiment, whereas "a scanner that flags every `strcpy`"
is a description of tools people actually run in CI today.

**Consequence for scope**: the flagged set is derived per class by asking *"is this class's
canonical C vulnerable shape expressed through a function a name-based scanner would flag on
sight?"* — not by porting Rust's or Zig's set. §5-§7 apply that test; §8 gives the resulting set.

**Alternatives considered**:
- *Key the boundary to raw pointer arithmetic (`p + i`, `*(p + i)`).* Rejected — pointer arithmetic
  is ubiquitous and idiomatic in correct C; a scanner flagging all of it would be useless rather
  than naive, and essentially every negative sample in the corpus would trip it, making the
  false-positive signal unattributable to any particular class.
- *Key it to `malloc`/`free`.* Rejected — every correct C program calls both. Not a plausible
  heuristic, and not on any real banned list.

---

## 3. Marker format and CLI: no new capability needed

**Decision**: C samples use the existing `// GOLD: CWE-XXX` line-comment marker, one per vulnerable
variant, on the line immediately above the sink. The only code change in the entire feature is
adding `"c"` to `tools/generate_gold.py`'s `--language` argparse `choices` list.

**Rationale**: `generate_gold.py`'s core is language-agnostic — `MARKER_RE` matches the comment text
regardless of language, and `VULN_FILE_RE`/`NEG_FILE_RE` match `\w+` extensions, which `c` satisfies.
`tools/evaluate_scanner.py` contains no language-specific code at all and needs no change
whatsoever. C99 and later support `//` line comments, so the existing marker syntax is valid C
without modification (this is the same situation as Java, Go, Rust, and Zig; only Python differs,
using `#`).

**Alternatives considered**: *Use `/* GOLD: CWE-XXX */` block comments for C89 compatibility.*
Rejected — it would require a second marker regex for no benefit; the corpus targets C99+ (§4), and
consistency with the four other `//`-comment languages is worth more than C89 support in files
nothing compiles.

---

## 4. Nothing in this repository compiles or executes C samples

**Decision**: C samples are static artifacts only. No compiler, build system, `Makefile`, or CI
toolchain is added. Samples target standard C (C99 or later) plus **widely-available POSIX
interfaces where a class cannot be expressed without them**. No third-party library, package
manager, or platform-specific extension is used.

**On the POSIX line specifically**: an ISO-C-only rule was considered first and rejected as
dishonest, because several in-scope classes have no ISO C expression at all — CWE-078's safe
counterpart needs `execv`, CWE-362 needs `pthread`, CWE-276 needs `chmod`/`open`, and CWE-918 needs
sockets. Writing the constraint as "standard library only" and then quietly using POSIX throughout
would make the constraint decorative. The honest line, and the one actually applied, is: **ISO C
first; POSIX where the class requires it; nothing beyond POSIX.** This is a scoping rule about
portability and reviewability, not a security argument, and §6 records the one place it was
initially — and wrongly — pressed into service as one.

**Rationale**: Identical to the stance `002` took for Rust and `003` for Zig, and load-bearing for
three separate reasons here:

1. **Constitution — Data & Artifact Standards.** C's canonical shapes for CWE-787/125/416 *are* the
   canonical shapes of real memory-corruption primitives. Not building or running them is what keeps
   the corpus a set of static demonstrations rather than a collection of working exploits (see §10).
2. **Determinism (Principle II).** Signed-overflow and use-after-free behavior in C is undefined;
   what a compiled sample actually *does* varies by compiler, version, and optimization level. A
   corpus whose ground truth depended on that would not be reproducible.
3. **Portability of review.** The gold standard is derived from source markers, so a reviewer needs
   only to read the file — no toolchain, no platform.

**Alternatives considered**: *Add a `Makefile` and compile samples in CI as a sanity check.*
Rejected on all three grounds above, and it would additionally require the vulnerable samples to
actually build and link — pressure toward making them *more* executable, i.e. exactly the wrong
direction.

---

## 5. Memory-safety classes reconsidered (FR-003, SC-003)

Each of the four classes is re-derived against C's own mechanism. The two questions asked per class
are **(a) include or omit for C?** and **(b) does its C shape route through a by-name-flaggable
function (§2)?**

### CWE-787 — Out-of-bounds Write → **Include**, `requires_dangerous_function_negative: yes`

C is the canonical setting for this class; no reconsideration is needed on inclusion. On the
boundary question, C's shape splits two ways, and both are idiomatic:

- an ordinary unchecked indexed write, `buf[idx] = val`, with `idx` never compared to the buffer's
  size — **no** flaggable function; and
- an unbounded copy into an undersized destination, `strcpy(small_dest, long_src)` /
  `memcpy(dest, src, attacker_len)` — **flaggable by name**.

Because the second shape exists and is the single most canonical C out-of-bounds-write pattern (and
the one every banned-function list targets), the class **does** need a Dangerous-Function Negative:
a `strcpy` whose destination is provably large enough for a literal source, which a name-based
scanner flags and a context-aware one does not.

Note this reaches the same `yes` verdict as Rust and Zig, but by a different route: there, the
guarded thing was a *marker* (`unsafe` block / disabled safety check); here it is a *call name*.

### CWE-125 — Out-of-bounds Read → **Include**, `requires_dangerous_function_negative: yes`

Mirrors CWE-787. Both shapes exist: unchecked indexed read (`return buf[idx];`) and a bulk read past
the source's bounds (`memcpy(dest, src, len)` with `len` exceeding `src`'s allocation, or `strlen`
walking a buffer that was never NUL-terminated). `memcpy` and `strlen` are both name-flaggable, so a
Dangerous-Function Negative applies: a `memcpy` whose length is derived from the *source's* actual
size rather than from untrusted input.

### CWE-416 — Use After Free → **Include**, `requires_dangerous_function_negative: **no**`

Inclusion is obvious. The boundary answer is **no**, and the reasoning is specific to C:

the C shape is `free(p);` followed later by `*p` or `p->field`. The only library call involved is
`free` — and `free` is not on any banned-function list, for the excellent reason that **every
correct C program calls it**. A scanner flagging every `free` would not be naive-but-plausible; it
would be inoperable. The danger here lives in the *temporal sequence* (free, then use), which no
name-based heuristic can see at all.

This lands on the same `no` as Zig's CWE-416 — but for a **different reason**, and the difference
matters. Zig's `no` was "no safety toggle is involved in the shape." C's `no` is "the function that
*is* involved is one no heuristic could ever flag." Both diverge from Rust's `yes`, which rested on
raw-pointer access requiring `unsafe`.

### CWE-119 — Improper Restriction of Operations within Memory Buffer Bounds → **Omit** (third independent derivation)

This is the class the feature description flagged as genuinely open for C, since C's unbounded-
library-function family (`strcpy`, `strcat`, `sprintf`) has no counterpart in Rust or Zig. It was
examined on the merits and **still omitted** — but the reasoning is C-specific, not inherited.

*The case for including it*: CWE-119 is the parent category, its MITRE description ("operations on a
memory buffer without restricting to correct bounds") reads like a literal description of `strcpy`,
and real C tooling ships dedicated rules for that function family. On its face, "unbounded library
copy" looks like a third thing alongside "OOB write" and "OOB read."

*Why it loses*: the corpus's established subsumption criterion is **outcome distinguishability**, not
mechanism distinguishability — that is the same test that omits CWE-077 in favor of CWE-078 for
every language. Applied here:

1. **Every concrete instance lands as 787 or 125.** An overflowing `strcpy` *is* an out-of-bounds
   write. A `strlen` past an unterminated buffer *is* an out-of-bounds read. There is no third
   outcome for a gold finding to point at.
2. **Mechanism variety is already the variant system's job.** The corpus expresses "same class,
   different route to it" through `vuln_variant_1` vs. `vuln_variant_2`, not through separate
   classes. §5's CWE-787 and CWE-125 decisions above deliberately assign the indexed shape and the
   unbounded-copy shape to the two variants of each class — which captures the distinction *inside*
   the class, where it belongs.
3. **Its distinct false-positive profile is already measured elsewhere.** The one genuinely new
   thing about the `strcpy` family is that it is name-flaggable — and that is exactly what the
   Dangerous-Function Negative layer (§2, User Story 3) exists to measure. Promoting CWE-119 to its
   own class would double-count the very distinction FR-007 was written to capture.
4. **It would break the gold contract.** A single `strcpy` line cannot carry both a CWE-119 and a
   CWE-787 marker: `generate_gold.py` enforces exactly one marker per vulnerable file, and two
   overlapping ground-truth findings on one sink would make scoring ambiguous — a direct conflict
   with Principle I.

**Decision**: omit, with the above recorded per-row in `corpus/TAXONOMY.md`. Reconsideration
genuinely happened and genuinely could have gone the other way; the C-specific argument that
resolved it (points 2-4) did not exist for Rust or Zig, whose omissions rested only on point 1.

---

## 6. Cross-cutting classes reconsidered where C's mechanism differs

### CWE-476 — NULL Pointer Dereference → **Include**, `requires_dangerous_function_negative: **no**`

Include, following Java/Go/Rust/Zig precedent (Python remains the sole omission). C's shape is the
classic unchecked-`malloc` dereference, or dereferencing a parameter that may be NULL.

The boundary answer is **no**, and this is a real divergence from *both* predecessors (Rust `yes`,
Zig `yes`). In Rust the null dereference required an `unsafe` block; in Zig it required
`@setRuntimeSafety(false)` around a `.?` unwrap. In C, `return *p;` on a possibly-NULL `p` requires
no keyword, no toggle, and no flaggable call — `malloc` is no more bannable than `free` (§5). There
is simply nothing for a name-based scanner to over-flag, so no Dangerous-Function Negative applies.

### CWE-190 — Integer Overflow or Wraparound → **Include**, `requires_dangerous_function_negative: no`

Include, following Java/Go/Rust/Zig (Python omitted for arbitrary-precision ints). C's canonical
shape is the allocation-size overflow: `malloc(count * size)` where the product wraps, yielding an
undersized buffer.

Per §4 and the spec's Edge Cases, the samples use **unsigned** arithmetic, whose wraparound is
well-defined by the standard, rather than signed overflow, which is undefined behavior a compiler
may optimize away entirely — keeping the vulnerability apparent from the source alone and
independent of compiler and optimization level. No flaggable function is involved → `no`. (Same
verdict as Rust and Zig, and here for essentially the same reason: arithmetic, not a library call.)

### CWE-362 — Race Condition → **Include**, `requires_dangerous_function_negative: no`

Include, following Java/Go/Rust/Zig (Python omitted). C's shape is a shared global mutated from
multiple `pthread_create` threads with no mutex held — a check-then-act on unguarded shared state.
`pthread_create` and `pthread_mutex_lock` are ordinary concurrency primitives, not banned functions,
so nothing here is name-flaggable → `no`.

Matches Zig's `no` and diverges from Rust's `yes` (where `static mut` access itself required
`unsafe`) — again for C's own reason rather than Zig's.

### CWE-502 — Deserialization of Untrusted Data → **Include**, `requires_dangerous_function_negative: yes`

Include, as for every prior language. C's shape is raw-memory reinterpretation of untrusted input:
`memcpy(&session, untrusted_bytes, sizeof session)` with no validation that the input buffer is even
that long, or a bare `(struct Session *)buf` cast.

`memcpy` is name-flaggable, so a Dangerous-Function Negative applies: the same `memcpy` performed
only after validating the input length against `sizeof` the target type. This is a `yes` for all
three of Rust, Zig, and C — the one class where all three languages route the danger through
something greppable, though the greppable thing differs each time (`unsafe`/`ptr::read`,
`@ptrCast`/`@alignCast`, `memcpy`).

### CWE-094 — Code Injection → **Include**, `requires_dangerous_function_negative: **no**`

Include, as for every prior language. C's standard library has no `eval`, so — exactly as for Rust
(`transmute` to a fn pointer) and Zig (`@ptrFromInt`) — the shape is reinterpreting an attacker-
influenced integer as a function pointer and calling it:
`void (*f)(void) = (void (*)(void))untrusted_addr; f();`

The boundary answer is **no**, diverging from both predecessors (Rust `yes`, Zig `yes`). In C this
is a plain *cast* — a language construct with no function call in it at all, and casts are far too
common to serve as any scanner's heuristic. Nothing name-flaggable is involved.

*On the `dlopen`/`dlsym` alternative*: loading an attacker-named module would be name-flaggable and
would flip this class to `yes`, so it deserves a real answer rather than a procedural one. An earlier
draft rejected it for being POSIX rather than ISO C — that reasoning was **wrong**, and is withdrawn:
§4 now permits POSIX where a class needs it, so the constraint would not have excluded `dlopen`
anyway.

The correct reason is taxonomic. `dlopen` with an attacker-controlled path is not primarily this
weakness: loading a module chosen by an attacker is **CWE-114 (Process Control)** or **CWE-427
(Uncontrolled Search Path Element)**, both of which are about *which trusted-looking artifact gets
loaded*, not about attacker-supplied data being executed as code. CWE-094's defining shape in a
compiled language with no interpreter is reinterpreting attacker *data* as something callable —
exactly what Rust's `transmute`-to-fn-pointer and Zig's `@ptrFromInt` do, and exactly what the bare
cast does here. Using `dlopen` would swap in a neighbouring weakness class to manufacture a boundary
flag, which is precisely backwards: the flag is supposed to follow from the shape, not the shape from
the desired flag.

So CWE-094 is `no` on the merits, and would remain `no` even under an unrestricted library policy.

### CWE-078 — OS Command Injection → **Include**, `needs_3rd_variant: yes`, `requires_dangerous_function_negative: **yes**`

Include with three variants, unchanged from every prior language. What *is* new: C's sink is
`system(cmd)` (and `popen`), and **`system` is on every banned-function list in existence** —
flawfinder flags it, CERT C restricts it, `banned.h` `#define`s it away.

So CWE-078 needs a Dangerous-Function Negative for C: `system("ls -la /var/log")` with a fully
literal, non-attacker-influenced argument is sound, and is exactly the finding C developers routinely
dismiss when triaging flawfinder output.

**This is the single strongest piece of evidence that C's set was derived independently rather than
inherited**: CWE-078 is flagged `no` for both Rust and Zig, because `std::process::Command` and
`std.process.Child` are ordinary APIs no tool bans by name. Only in C does this class acquire a
boundary requirement — and it does so for a reason rooted in C's actual tooling ecosystem.

---

## 7. Remaining parity classes

The remaining 14 classes — CWE-079, 089, 020, 022, 352, 434, 862, 287, 798, 918, 306, 269, 863, 276
— port to C at parity with no taxonomy question raised. Each keeps its existing
`needs_3rd_variant` flag (only CWE-079 and CWE-089 among them, alongside CWE-078 from §6), and each
takes `requires_dangerous_function_negative: no`, having been checked individually against §2's test:

- **CWE-022 / CWE-434 / CWE-276** route through `fopen`/`chmod`/`fchmod` — real sinks, but not
  banned-by-name functions (no tool flags every `fopen`; the flaw is the unvalidated path or the
  permissive mode, not the call).
- **CWE-079 / CWE-089** build strings. To keep the boundary axis clean, these deliberately use
  `snprintf` with a correct bound rather than `sprintf`/`strcpy`, so the sample's flaw is
  unambiguously the missing escaping/parameterization and not an incidental buffer issue that would
  conflate the class with CWE-787.
- **CWE-918** uses `gethostbyname`/`connect`; **CWE-798** is a hardcoded constant with no call;
  **CWE-020, 352, 862, 287, 306, 269, 863** are logic/authorization classes with no library sink at
  all.

Sink selection is otherwise standard-library-only per §4: `system`/`popen` (078), `fopen`/`fwrite`
(022, 434, 276), `malloc`/`free` (020, 190, 416), `memcpy`/`strcpy`/`strlen` (787, 125, 502),
`getenv` (798's negative), `pthread_*` (362), `chmod`/`fchmod` (276).

---

## 8. Resulting decision summary

**23 applicable classes for C** (same count as Rust and Zig, reached independently), omitting
CWE-077 (subsumed by CWE-078, unchanged for every language) and CWE-119 (§5).

**Dangerous-Function Negative set — 4 classes**: CWE-787, CWE-125, CWE-502, CWE-078.

Comparing all three boundary sets side by side:

| Class | Rust (`unsafe`) | Zig (`@setRuntimeSafety`) | C (banned function) |
|---|---|---|---|
| CWE-787 | yes | yes | **yes** (`strcpy`/`memcpy`) |
| CWE-125 | yes | yes | **yes** (`memcpy`/`strlen`) |
| CWE-502 | yes | yes | **yes** (`memcpy`) |
| CWE-078 | no | no | **yes** (`system`) ← unique to C |
| CWE-476 | yes | yes | **no** ← C drops it |
| CWE-094 | yes | yes | **no** ← C drops it |
| CWE-416 | yes | **no** | **no** (different reason than Zig's) |
| CWE-362 | yes | **no** | **no** (different reason than Zig's) |
| **Total** | **7** | **5** | **4** |

Three languages, three different sets, three different sizes. The stable core is {787, 125, 502} —
the classes where all three languages route danger through *something* a grep can find. Everything
else moves, and C both **drops** two classes both predecessors flagged (476, 094) and **adds** one
neither did (078).

**Projected corpus size**: 23 classes; 49 vulnerable variants (3 each for CWE-079/089/078, 2 each
for the other 20); 27 negative samples (one per class, plus a second for each of the 4
Dangerous-Function classes); 76 sample files plus one generated `gold.sarif.json`.

---

## 9. Guard against false convergence

Several C verdicts coincide with a predecessor's. To keep the independence claim honest, each is
recorded with *why* it coincides:

| Verdict | Coincides with | Same reason? |
|---|---|---|
| CWE-119 omitted | Rust, Zig | **No** — Rust/Zig rested on outcome-subsumption alone; C additionally had to defeat the unbounded-library-function argument, which does not exist in either predecessor (§5). |
| CWE-416 boundary `no` | Zig | **No** — Zig: "no safety toggle in the shape." C: "the only call involved (`free`) is unbannable." (§5) |
| CWE-362 boundary `no` | Zig | **No** — same distinction as CWE-416. (§6) |
| CWE-787/125/502 boundary `yes` | Rust, Zig | **No** — all three guard a different thing: a keyword region, a safety toggle, a call name. (§5, §6) |
| CWE-190 boundary `no` | Rust, Zig | **Yes** — genuinely the same reason in all three: it is arithmetic, with no marker and no call to flag. Recorded as a true convergence rather than dressed up as a distinction. (§6) |
| 23-class total | Rust, Zig | **Coincidence** — same count, different composition rationale; C's total is the arithmetic result of §5-§7, not a target that was aimed at. |

The one class where C's answer was genuinely contested is CWE-094 (§6): a `dlopen`/`dlsym` shape
would have made it `yes`. The first draft kept it `no` on a library-policy technicality, which was
the wrong reason and has been withdrawn; the decision now rests on the taxonomic argument that
`dlopen`-with-attacker-path is CWE-114/CWE-427 rather than CWE-094, and therefore holds even under
an unrestricted library policy. Recorded so a future reader can see the decision was contested, and
which argument actually carries it.

---

## 10. Exploit-primitive safety review (FR-009, SC-004)

**Decision**: memory-safety samples demonstrate the flawed *pattern* only. Specifically prohibited
in every C sample: shellcode or any embedded machine code; an overwrite crafted to land on a
specific return address, saved frame pointer, GOT/PLT entry, or function pointer; ROP/JOP gadget
scaffolding; and any offset tuned to a real target's memory layout.

**Rationale**: this constraint binds harder for C than for any prior language, because C's canonical
CWE-787/125/416 shapes are also the canonical shapes of weaponizable primitives — the gap between
"demonstrates an out-of-bounds write" and "is an exploit" is narrower here than in Rust or Zig. The
samples stay on the correct side by writing to an obviously-synthetic local buffer with an
obviously-synthetic index, never targeting control-flow data. Combined with §4 (nothing compiles
them), the artifacts remain static teaching examples. `tasks.md` carries an explicit audit task for
this, and it is the one review item that cannot be delegated to the generator.
