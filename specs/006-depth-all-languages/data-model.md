# Phase 1 Data Model: Depth Samples for the Remaining Five Languages

Extends `005-interprocedural-depth/data-model.md`. Every entity keeps its shape; this feature adds no
field and changes no type. What it adds is a per-language definition for one existing concept and a
sharpened statement of one existing rule.

## VulnerabilityClass — unchanged

`is_flow_bearing` was recorded language-independently in `005` precisely so this feature would not
need to re-litigate eligibility. The eligible set per language is
`applicable_languages ∩ is_flow_bearing`, already derivable from `corpus/TAXONOMY.md`:

| Language | Applicable | Flow-bearing (eligible for depth) |
|---|---|---|
| Java | 20 | 10 — CWE-079, 089, 078, 020, 022, 434, 190, 502, 918, 094 |
| Go | 20 | 10 — same as Java |
| Python | 17 | 9 — as Java/Go, less CWE-190 (arbitrary-precision integers) |
| Rust | 23 | 12 — as Java/Go, plus CWE-787, CWE-125 |
| Zig | 23 | 12 — same as Rust |
| C | 23 | 12 — same as Rust |

No column is added. Per-language depth *coverage* is recorded as a taxonomy note, not a new field —
coverage is a fact about the corpus's contents, and the file listing is already authoritative for it.

## Sample — unchanged in shape

`depth_shape`, `negative_subtype`, `file_path`, and the marker rules are all as `005` defined them.
Two clarifications, no changes:

- `file_path` extends to the five languages' extensions (`.java`, `.go`, `.rs`, `.zig`, `.c`/`.h`)
  through the already-generic layout contract.
- A C cross-file group may contain a `.h` file. It is an ordinary member of the group: it carries no
  marker, and it counts toward the group's two-file minimum. See the constraint below.

## Language Cross-File Boundary (new concept, no new field)

The construct that constitutes a file boundary for a given language's scanners. Recorded here
because a single definition of "cross-file" does not survive across languages (research.md §4).

| Language | Boundary | Group layout | Constraint that makes it real |
|---|---|---|---|
| C | Translation unit | `handler.c` + `sink.c` + `sink.h` | The header MUST contain a prototype only. A header carrying a function body collapses the group into one translation unit after preprocessing, and the boundary silently disappears. |
| Java | Class file in a package | `Handler.java` + `SinkClass.java` | Same directory, default package, matching the existing corpus. |
| Go | Package member across files | `handler.go` + `sink.go` | Both files MUST declare the **same** package. gosec and `go build` reject a directory whose files disagree, and a group that trips this is unanalyzable by real Go tooling. |
| Rust | Module | `handler.rs` + `sink.rs` | Linked by `mod sink;` / `use sink::…`. |
| Zig | Imported file | `handler.zig` + `sink.zig` | Linked by `@import("sink.zig")`. |

## Validation rules

All rules from `005` apply unchanged, plus:

- **Sharpened** (research.md §1): the sink MUST NOT contain any construct that *reveals the value's
  untrusted origin*. This replaces `005`'s narrower "must not compose the dangerous value", which
  would have excluded CWE-190 — whose sink necessarily contains the overflowing arithmetic — and
  CWE-787, whose sink necessarily contains the indexed access. String composition at the sink is
  still forbidden; arithmetic and indexing are not, because they are inert on their own.
- **New**: a C cross-file group's header file MUST NOT contain a function body.
- **New**: a Go cross-file group's files MUST declare the same package.
- **New**: each language's cross-file boundary is fixed per the table above; a group that splits files
  without crossing that language's boundary does not satisfy FR-006.

## Operator Sink (new concept, no new field)

A dangerous operation that is a language operator rather than a library call — an unchecked indexed
access (CWE-787, CWE-125) or an overflowing arithmetic expression (CWE-190).

Worth naming because it changes what a depth sample measures. Every other class has a library sink a
name-based scanner can flag with no analysis at all, which is why CWE-078 stays detectable at any
depth. An operator sink has no name to match: `readings[index] = value` is textually identical to
every safe array write in the program. For these classes, following the flow is not one signal among
several — it is the only one, so a scanner either does the analysis or scores zero.
