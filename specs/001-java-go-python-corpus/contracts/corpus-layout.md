# Contract: Corpus Directory Layout

**Consumers**: scanner integrators (spec SC-005), reviewers (spec SC-002), `tools/generate_gold.py`.

## Layout

```text
corpus/
├── java/
│   ├── cwe-<3-digit-id>-<slug>/
│   │   ├── vuln_variant_1.java
│   │   ├── vuln_variant_2.java
│   │   ├── vuln_variant_3.java     # present only where a 3rd variant is warranted
│   │   └── negative_1.java
│   └── gold.sarif.json             # generated; one file for the whole java/ tree
├── go/
│   └── ... (identical pattern, .go files)
└── python/
    └── ... (identical pattern, .py files)
```

## Rules

- One directory per `(language, cwe_id)` pair; the directory name is always
  `cwe-<3-digit-id>-<slug>` (e.g. `cwe-089-sql-injection`) — stable, sortable, and
  self-describing without external documentation (FR-008).
- A class's vulnerable variants and its negative sample(s) live in the **same** directory — a
  reviewer or scanner integrator never needs to cross-reference a second tree to see a class's
  full picture (SC-002).
- File naming within a class directory: `vuln_variant_<N>.<ext>` for vulnerable samples
  (`N` = 1, 2, or 3, contiguous from 1), `negative_<N>.<ext>` for negative samples (`N` ≥ 1,
  contiguous from 1).
- Exactly one `gold.sarif.json` per language, at `corpus/<language>/gold.sarif.json` — not one
  per class directory — so a scanner integrator points at a single, stable file per language
  regardless of how many classes exist (FR-010, SC-005).
- A language directory (`corpus/<language>/`) contains only classes where that language appears
  in the class's `applicable_languages` (data-model.md) — there are no empty placeholder
  directories for inapplicable classes.
