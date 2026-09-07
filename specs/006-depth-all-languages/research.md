# Phase 0 Research: Depth Samples for the Remaining Five Languages

Resolves the three questions the Python pilot never faced, and records the per-language decisions
written into `corpus/TAXONOMY.md` and the sample layout. Section numbers are referenced from
`plan.md`, `data-model.md`, and `tasks.md`.

No tooling changes: the generator, layout contract, marker format, naming convention, and
`tools/recall_by_shape.py` all already support depth samples (`005`). This feature is corpus content
plus per-language judgment.

---

## 1. Sharpening the rule the pilot got wrong (applies to everything below)

`005` shipped cross-file samples whose sink module composed the dangerous value itself —
`cursor.execute(f"SELECT ... {user_id}")` — which made the sink file self-sufficient to flag. Bandit
scored 0.500 on cross-file against 0.189 on single-function: the samples meant to be hardest were the
easiest. FR-003 carries the fix forward.

But FR-003's wording ("receive an already-composed dangerous value rather than building one") does not
survive contact with the classes this feature adds. **CWE-190's sink necessarily contains the
overflowing arithmetic** — move `count * size` to the caller and the caller becomes the sink. Taken
literally, FR-003 would exclude the class outright.

**Decision**: the operative principle is sharper than "don't compose". It is:

> **The sink must not contain any construct that reveals the value's untrusted origin.**

In the injection classes, an f-string or concatenation at the sink *is* that evidence — it shows raw
input being woven into a command, query, or path. In CWE-190, `count * size` reveals nothing:
`count` is an ordinary parameter, textually identical whether it came from a request or a constant.
In CWE-787, `readings[index] = value` is likewise inert on its own.

This reformulation keeps the pilot's fix intact for every class it was written for, while admitting
the operator-sink classes on their merits. §5 gives the mechanical check.

---

## 2. Q1 — Memory-safety classes (CWE-787, CWE-125): **include**, and they are the best samples here

**Decision**: include for Rust, Zig, and C. The attacker-controlled index or length arrives from
another function or file; the unchecked indexed access is the sink.

```c
/* handler.c — source side */
void handle_request(const char *raw_index, unsigned char value) {
    size_t index = (size_t)atoi(raw_index);
    store_reading(index, value);
}

/* storage.c — sink side, a different translation unit */
void store_reading(size_t index, unsigned char value) {
    /* GOLD: CWE-787 */
    readings[index] = value;
}
```

**Rationale**: these are the sharpest depth samples the corpus can contain, and for a reason unique
to them. Every other class has a *library sink* — `execute`, `system`, `open`, `pickle.loads` — which
a name-based scanner can flag without any analysis at all. That is why CWE-078 stays detectable by
Bandit even after `005`'s fix (§6). An indexed access has **no name to match**. `readings[index]`
is indistinguishable from every safe array access in the program; the only way to know it is
dangerous is to know where `index` came from.

So for these classes, depth is not one signal among several — it is the *only* signal. A scanner
either does the analysis or scores zero. Nothing else in the corpus isolates the property this
cleanly.

Per-language sink mechanism is unchanged from each language's existing single-function variants —
Rust keeps its `unsafe` raw-pointer access, Zig its `@setRuntimeSafety(false)` scope, C its bare
indexed access. Only the origin of the index moves.

**Exploit-primitive constraint** (`004` research §10) carries over unchanged: writes target an
obviously-synthetic buffer, never a return address, saved frame pointer, GOT entry, or function
pointer.

---

## 3. Q2 — Integer overflow (CWE-190): **include**, on the negative's strength

**Decision**: include for Java, Go, Rust, Zig, and C (every language it applies to; Python has
arbitrary-precision integers and does not).

**Rationale**: this one is genuinely arguable, and the argument turns on the negative sample rather
than the vulnerable one.

*The case against*: unlike CWE-787, this sink is not inert. "A multiplication feeding an allocation"
is a recognizable pattern, and rules for it exist. A scanner could flag the sink without knowing
where the operand came from — so depth appears to add nothing.

*Why it is included anyway*: the vulnerable and safe versions have **byte-identical sinks**. Both
compute `count * size` and allocate; the only difference is whether an earlier function bounded
`count`. So a scanner that flags the pattern locally flags both, taking a false positive on the
Path-Sanitized Negative. Discrimination arrives through precision rather than recall — exactly the
mechanism `005` established, and exactly what the sink-only gold design was built to support.

That makes CWE-190 a *weaker* depth sample than CWE-787 but a real one, and it costs nothing beyond
the two files. Recorded as a deliberate, reasoned inclusion rather than an assumed one (FR-005).

---

## 4. Q3 — What "cross-file" means, per language

**Decision**: defined per language as the boundary a scanner must actually resolve a reference
across. All five have one; none needs FR-007's "no meaningful boundary" escape hatch.

| Language | Cross-file boundary | Layout |
|---|---|---|
| **C** | **Translation unit** — the strongest of the five | `handler.c` + `sink.c` + `sink.h`; handler includes only the *header*, so it sees a prototype and nothing else |
| Java | Class file within a package | `Handler.java` + `SinkClass.java`, same directory, default package |
| Go | Package member across files | `handler.go` + `sink.go`, **both `package crossfile`** in the group directory |
| Rust | Module | `handler.rs` + `sink.rs`, linked by `mod sink;` / `use sink::…` |
| Zig | Imported file | `handler.zig` + `sink.zig`, linked by `@import("sink.zig")` |

**On C, which `005` flagged as genuinely ambiguous and is now resolved**: the ambiguity was real but
narrower than it looked. A *header-only* split is fake — `#include "sink.h"` textually pastes the
body in, so after preprocessing there is one translation unit and no boundary at all. A *translation
unit* split is the opposite: `handler.c` includes only the declaration, while the definition
containing the sink lives in `sink.c`, reached at link time. A scanner analyzing one TU at a time —
which is how C analysis conventionally works — genuinely cannot see across it.

So C's cross-file samples put the **sink body in a separate `.c` file** and the header carries a
prototype only. The rule to preserve: a header must never contain a function body, or the sample
silently collapses back into a single-file one.

**On Go, which carries a real toolchain constraint**: `docs/SCANNER_COMPARISON.md` already records
that gosec (like `go build`) requires every `.go` file in a directory to belong to one package — the
first gosec run against `corpus/go/` returned zero results for exactly this reason. The existing
corpus works around it by giving each sample file its own package (`package vuln_variant_1`). A
cross-file group is its own directory, so both of its files can and must share **one** package, which
satisfies the constraint and makes the group analyzable. This is a case where getting the layout
wrong would produce a sample no real Go scanner could read at all.

**On Java**: existing samples carry no package declaration, so a group is two classes in the same
directory in the default package. The boundary is the class file, which is what a file-at-a-time
Java scanner must cross.

---

## 5. Verifying the sink stays inert, without an AST per language

**Decision**: extend the structural contract test to all six languages using a **per-language token
check on the sink statement**, rather than parsing five more grammars.

`005`'s check parses Python's AST and rejects an f-string, `+`/`%`, or `.format()` in the sink
function. There is no stdlib parser for Java, Go, Rust, Zig, or C, and adding five parsers to test a
one-line property is disproportionate.

Instead, the sink statement (the marked line and its continuation) is checked for the language's
string-composition constructs:

| Language | Rejected at the sink |
|---|---|
| Python | f-string, `+` on strings, `%`, `.format(` |
| Java | `+` on strings, `String.format(`, `.concat(` |
| Go | `+` on strings, `fmt.Sprintf(` |
| Rust | `format!(`, `+` on strings, `.push_str(` |
| Zig | `std.fmt.allocPrint(`, `++`, `std.mem.concat(` |
| C | `sprintf(`, `snprintf(`, `strcat(`, `strcpy(` |

Deliberately **not** rejected: arithmetic (`*`, `-`) and indexing (`[`), which are the operator sinks
of §2 and §3 and reveal nothing about a value's origin (§1). This is a heuristic, not a proof — but
it catches precisely the defect that actually occurred, at a fraction of the cost of parsing, and it
fails loudly if a future sample reintroduces it.

---

## 6. Scope and expected measurement

**Allocation**, following the pilot: every eligible class gets one inter-procedural sample and one
Path-Sanitized Negative; cross-file samples go to four classes per language, chosen to span sink
kinds rather than to be exhaustive — cross-file capability is a single scanner property.

| Language | Eligible classes | Cross-file subset | New files | Growth |
|---|---|---|---|---|
| Java | 10 | 089, 078, 079, 022 | 28 | 63 → 91 (+44%) |
| Go | 10 | 089, 078, 079, 022 | 28 | 63 → 91 (+44%) |
| Rust | 12 | 089, 078, **787**, 022 | 32 | 78 → 110 (+41%) |
| Zig | 12 | 089, 078, **787**, 022 | 32 | 77 → 109 (+42%) |
| C | 12 | 089, 078, **787**, 022 | 36 (groups carry a header) | 76 → 112 (+47%) |

Rust, Zig, and C swap XSS for CWE-787 in the cross-file subset so the **operator sink** (§2) is
exercised across a file boundary in every language that has one — the single sharpest sample
available. All five stay inside SC-007's guard rail.

**Expected measurement** (SC-003), predicted before running anything so the prediction can be wrong:

- Real scanners exist and are runnable for **Go** (gosec) and **Java/Go** (Semgrep). Rust, Zig, and C
  have no scanner already benchmarked in this repository, so their per-shape numbers will come from
  the modelled fixtures, recorded as such.
- CWE-078 will stay detectable at any depth wherever a scanner flags its sink by name — `os.system`
  for Bandit, `exec.Command` patterns for gosec. This is a property of the class, not a failure of
  the sample (`005` established the same for Python).
- CWE-787/125 should score **zero** for every name-based scanner at every depth, because there is no
  name to match. If a scanner does find them, it is doing real analysis and the corpus should say so.
