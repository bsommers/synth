# Contract Addendum: Corpus Layout and Generator CLI (Depth Samples)

**Feature**: `specs/005-interprocedural-depth/spec.md`

Extends `specs/001-java-go-python-corpus/contracts/corpus-layout.md`,
`.../contracts/marker-format.md`, and `.../contracts/cli-generate.md`. Read those first.

Unlike the addenda from `002`, `003`, and `004` — each of which added one value to a `--language`
choices list — this addendum adds new sample shapes. It **changes no existing rule**: every corpus
valid under the prior contract remains valid, byte for byte, which SC-006 asserts by requiring all
six pre-existing gold files to be identical afterward.

## 1. The variant-count rule is unchanged (explicitly)

`corpus-layout.md`'s numbering of vulnerable variants and `cli-generate.md`'s requirement that the
count match the taxonomy **exactly** both stand, untouched.

An earlier draft of this addendum relaxed the exact count to a minimum and converted the taxonomy's
`needs_3rd_variant` boolean to an integer. That was dropped: depth samples use distinct filenames, so
they are collected as a separate category and never counted against the variant check at all — tested
empirically before the decision (`specs/005-interprocedural-depth/research.md` §3). Only
`vuln_variant_<N>` files count toward a class's variant requirement.

This is recorded rather than silently omitted because "does a depth sample count as a variant?" is
the first question a future contributor will ask. The answer is no, deliberately: a variant is another
way of writing the same single-function shape, while a depth sample is a different shape on a
different axis, and one counter spanning both would be less informative than two.

## 2. Depth shapes and their file naming (new)

A class directory may now contain three shapes of vulnerable sample and three of negative sample.
The shape is encoded in the name so a reviewer reads it off a directory listing without consulting
the taxonomy (spec FR-010/SC-002):

```text
corpus/<language>/cwe-<id>-<slug>/
├── vuln_variant_<N>.<ext>          # single_function  — unchanged, still the default shape
├── vuln_interproc_<N>.<ext>        # interprocedural  — one file, source and sink in
│                                   #   different functions
├── vuln_crossfile_<N>/             # cross_file       — a DIRECTORY, one logical sample
│   ├── <module_a>.<ext>            #   untrusted source enters here
│   └── <module_b>.<ext>            #   sink lives here; carries the GOLD marker
├── negative_<N>.<ext>              # ordinary negative — unchanged
├── negative_interproc_<N>.<ext>    # Path-Sanitized Negative, single file
└── negative_crossfile_<N>/         # Path-Sanitized Negative, multi-file
```

- `<N>` is contiguous from 1 **within each shape**, so `vuln_variant_1` and `vuln_interproc_1`
  coexist without collision.
- Filenames inside a `vuln_crossfile_<N>/` group are free-form and should describe each file's role
  (`handler`, `database`, `render`) rather than being index-numbered — the group is one sample, not
  a numbered series.
- A `vuln_crossfile_<N>/` group MUST contain at least two files. A one-file group is not cross-file
  and belongs as an `interproc` sample instead.

## 3. Marker rules at group scope (extended)

`marker-format.md`'s rules apply unchanged for single-file shapes. For a `vuln_crossfile_<N>/` group
they apply at **group** scope rather than file scope:

- Exactly **one** `GOLD: CWE-XXX` marker across all files in the group, combined. Two markers in one
  group is an error, not two findings — the group is one logical vulnerability.
- The marker lives in the file containing the sink, on the line immediately above it. The finding is
  recorded on the following line, identical to the existing rule.
- Every other file in the group carries **no** marker, exactly like a negative sample.
- A `negative_crossfile_<N>/` group carries no marker in any file.

## 4. Gold output: unchanged shape (explicitly)

A cross-file group produces **exactly one** SARIF result, whose `artifactLocation.uri` is the sink
file within the group and whose `region.startLine` is the line after the marker. It is
indistinguishable in form from any other finding in the corpus.

No `codeFlows`, no `relatedLocations`, no second result for the source file. Per constitution
Principle V, richer flow-aware scoring may be layered on later but must not change this baseline
sink-proximity result — so the baseline is deliberately left exactly as it is
(`specs/005-interprocedural-depth/research.md` §1).

## 5. New tool: `tools/recall_by_shape.py`

A separate CLI tool reports recall partitioned by depth shape, so a scanner's ability to follow flows
can be measured in isolation from its class coverage:

```text
python tools/recall_by_shape.py --gold corpus/<lang>/gold.sarif.json \
                                --scanner <scanner output>.sarif.json
```

It partitions gold findings by file path — `vuln_variant_*` → `single_function`, `vuln_interproc_*` →
`interprocedural`, `vuln_crossfile_*/` → `cross_file` — and reports recall within each partition,
plus the per-class breakdown needed to hold the class set fixed when comparing shapes.

It is a **separate tool**, not an addition to `evaluate_scanner.py`, so the baseline comparator stays
untouched (§4). Output is JSON on stdout with a non-zero exit and stderr message on error, per
Principle III. Because it computes a metric, Principle IV's test-first rule applies to it.

## 6. Everything else: unchanged

- `evaluate_scanner.py` is untouched by this feature. No matching, tolerance, or metric behavior
  changes.
- Output shape (stdout JSON summary), exit codes, and the determinism guarantee are identical, with
  the existing `"language"` key unchanged.
- One `gold.sarif.json` per language, at `corpus/<language>/gold.sarif.json`, unchanged.
- The `--language` choices list is unchanged by this feature; no new language is added.
