# Contract Addendum: Cross-File Groups in Java, Go, Rust, Zig, and C

**Feature**: `specs/006-depth-all-languages/spec.md`

Extends `specs/005-interprocedural-depth/contracts/corpus-layout-depth-addendum.md`, which defined
the depth-sample shapes, their naming, and their marker rules. **Nothing there changes.** This
addendum only says what a cross-file group looks like in each of the five remaining languages, since
"split across two files" means something different in each and, in two of them, getting it wrong
produces a sample that is not actually cross-file or that real tooling cannot read at all.

No generator change, no CLI change, no marker-format change.

## 1. Group layout per language

The group directory and naming (`vuln_crossfile_<N>/`, `negative_crossfile_<N>/`), the one-marker-per-
group rule, the two-file minimum, and the finding-at-the-sink rule are unchanged.

```text
C     vuln_crossfile_1/{handler.c, sink.c, sink.h}   header = prototype ONLY
Java  vuln_crossfile_1/{Handler.java, SinkClass.java}
Go    vuln_crossfile_1/{handler.go, sink.go}         both files: SAME package
Rust  vuln_crossfile_1/{handler.rs, sink.rs}         linked by `mod sink;` / `use sink::…`
Zig   vuln_crossfile_1/{handler.zig, sink.zig}       linked by `@import("sink.zig")`
```

## 2. Two constraints that are load-bearing, not stylistic

**C — the header must contain a prototype only.** A header carrying a function body is textually
pasted into the includer, so after preprocessing there is one translation unit and no boundary at
all. The sample would look cross-file while requiring no cross-file analysis whatsoever. The sink
body therefore lives in `sink.c`; `handler.c` includes only `sink.h` and sees a declaration. This is
the resolution of the ambiguity `005` flagged when it rejected C as the pilot language.

**Go — both files in a group must declare the same package.** gosec (like `go build`) requires every
`.go` file in a directory to belong to one package;
[`docs/SCANNER_COMPARISON.md`](../../../docs/SCANNER_COMPARISON.md) records that the first gosec run
against `corpus/go/` returned zero results for exactly this reason. The single-file samples work
around it by giving each file its own package. A cross-file group is its own directory, so its files
must share one package — otherwise no real Go scanner can analyze the group at all.

## 3. The sink must stay inert (sharpened from `005`)

`005` required that a depth sample's sink receive an already-composed dangerous value rather than
build one. That wording does not survive the classes this feature adds: CWE-190's sink necessarily
contains the overflowing arithmetic, and CWE-787's necessarily contains the indexed access.

The operative rule is therefore stated as:

> The sink MUST NOT contain any construct that reveals the value's untrusted origin.

String composition at the sink remains forbidden — an interpolation or concatenation there is exactly
that evidence, and its presence is what made `005`'s first cut of cross-file samples measurably
*easier* than its single-function ones. Arithmetic and indexing at the sink are permitted, because
they are textually identical whether the operand came from a request or a constant.

Checked per language by token, not by parsing (research.md §5):

| Language | Rejected in the sink statement |
|---|---|
| Python | f-string, `+` on strings, `%`, `.format(` |
| Java | `+` on strings, `String.format(`, `.concat(` |
| Go | `+` on strings, `fmt.Sprintf(` |
| Rust | `format!(`, `+` on strings, `.push_str(` |
| Zig | `std.fmt.allocPrint(`, `++`, `std.mem.concat(` |
| C | `sprintf(`, `snprintf(`, `strcat(`, `strcpy(` |

## 4. Everything else: unchanged

- `tools/generate_gold.py` and `tools/evaluate_scanner.py` are both untouched.
- `tools/recall_by_shape.py` classifies shapes by path and already handles every language.
- Depth samples remain a category distinct from vulnerable variants, never counted toward a class's
  variant requirement.
- One `gold.sarif.json` per language, unchanged.
