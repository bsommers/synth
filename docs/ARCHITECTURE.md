# Architecture

## Data flow

```text
 corpus/<lang>/cwe-<id>-<slug>/            corpus/<lang>/                tools/evaluate_scanner.py
 ┌─────────────────────────┐               ┌──────────────────┐         ┌───────────────────────┐
 │ vuln_variant_1.<ext>    │               │                  │         │                       │
 │   // GOLD: CWE-089  ────┼──┐            │                  │  gold   │  --gold ───┐          │
 │ vuln_variant_2.<ext>    │  │  tools/     │                  │◄────────┤            ├─► metrics │
 │   // GOLD: CWE-089  ────┼──┼─generate_   │  gold.sarif.json │         │  --scanner ─┘  (JSON)  │
 │ negative_1.<ext>        │  │  gold.py   ─┼─►(generated,      │◄────────┤   (any SARIF          │
 │   (no marker)           │  │            │  committed)      │ scanner │    v2.1.0 file)        │
 └─────────────────────────┘  │            └──────────────────┘  output └───────────────────────┘
                               │
                        corpus/TAXONOMY.md
                     (which classes, how many
                      variants, per language)
```

Two small, independent, stdlib-only Python CLIs do all the work:

- **`tools/generate_gold.py`** walks a `corpus/<language>/` tree, extracts `GOLD: CWE-###` marker
  comments, validates them against `corpus/TAXONOMY.md`'s rules, and writes that language's
  `gold.sarif.json`. It never reads scanner output.
- **`tools/evaluate_scanner.py`** reads two SARIF files — a gold file and a scanner's output —
  and reports precision/recall/F1. It has no awareness of the corpus's directory structure or
  marker format at all; it only understands SARIF.

Neither tool imports the other. The only thing that connects them is the `gold.sarif.json` file
format itself (SARIF v2.1.0), which is why `evaluate_scanner.py` can be pointed at *any*
SARIF-emitting scanner, not just ones that know about this corpus.

## Why the gold file is generated, not hand-written

The marker lives in the source file next to the code it describes (see
[CORPUS.md](./CORPUS.md#the-gold-marker) for the exact format). `generate_gold.py` derives
`gold.sarif.json` from those markers rather than a human maintaining a parallel SARIF file by
hand. This is a direct application of
[constitution Principle I (Gold Standard Supremacy)](../.specify/memory/constitution.md#i-gold-standard-supremacy):
there is exactly one place a vulnerability's location is recorded, so it cannot silently drift
out of sync with the code as samples are edited. Regenerating from an unchanged tree is required
to produce a byte-identical file — see
[Principle II (Deterministic, Reproducible Comparison)](../.specify/memory/constitution.md#ii-deterministic-reproducible-comparison)
— which is what lets `gold.sarif.json` be committed to git and diffed like any other source file.

## Repository layout

```text
corpus/
├── TAXONOMY.md            # pinned CWE Top 25 edition, per-language applicability,
│                          # and which classes need a 3rd variant
├── STATUS.md              # append-only rollout completion log
├── README.md              # corpus-specific quick reference
├── java/  go/  python/
│   └── cwe-<id>-<slug>/
│       ├── vuln_variant_1.<ext> … vuln_variant_3.<ext>
│       ├── negative_1.<ext>
│       └── (language's gold.sarif.json lives one level up)
│   └── gold.sarif.json    # generated; committed; one per language

tools/
├── generate_gold.py       # markers → gold.sarif.json
└── evaluate_scanner.py    # gold vs. scanner SARIF → precision/recall/F1

tests/
├── unit/                  # test-first coverage for both tools' logic
├── contract/              # per-language self-consistency (gold vs. itself == perfect score)
└── fixtures/              # over-flagging SARIF fixtures proving negative samples are exercised

specs/001-java-go-python-corpus/   # the Spec Kit artifacts this feature was built from:
                                    # spec.md, plan.md, tasks.md, research.md, data-model.md,
                                    # contracts/, quickstart.md
```

## Design decisions and their rationale

The `specs/001-java-go-python-corpus/` directory is not just historical record — it's live
reference documentation:

- [`research.md`](../specs/001-java-go-python-corpus/research.md) — every non-obvious decision
  (taxonomy edition, marker format, variant strategy, harness scope, directory convention, SARIF
  validation approach) with rejected alternatives and why.
- [`data-model.md`](../specs/001-java-go-python-corpus/data-model.md) — the entities
  (`VulnerabilityClass`, `Sample`, `GoldFinding`, `LanguageCorpus`) and their validation rules.
- [`contracts/`](../specs/001-java-go-python-corpus/contracts/) — the exact CLI and file-format
  contracts: [`cli-generate.md`](../specs/001-java-go-python-corpus/contracts/cli-generate.md),
  [`cli-evaluate.md`](../specs/001-java-go-python-corpus/contracts/cli-evaluate.md),
  [`marker-format.md`](../specs/001-java-go-python-corpus/contracts/marker-format.md),
  [`corpus-layout.md`](../specs/001-java-go-python-corpus/contracts/corpus-layout.md).

## Constitution alignment

Every architectural choice above traces back to a numbered principle in the
[project constitution](../.specify/memory/constitution.md) — that document is the actual
authority; this page is a map to it, not a replacement for it.
