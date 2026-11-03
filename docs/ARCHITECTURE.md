<p align="center"><img src="../assets/brand/mark-512.png" alt="Synth logo" width="96"></p>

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

```mermaid
graph TD
    M[Source samples with GOLD markers] --> G[tools/generate_gold.py]
    T[corpus/TAXONOMY.md] --> G
    G --> S[corpus/lang/gold.sarif.json]
    X[Scanner or agent SARIF] --> E[tools/evaluate_scanner.py]
    S --> E
    E --> R[Metrics JSON + CIs]
    S --> D[recall_by_shape / score_codeflows / evaluate_sanitizers]
    X --> D
    R --> B[generate_dashboard / generate_badges]
    D --> B
    B --> W[scripts/build_site.sh static site]
```

Two small, independent, stdlib-only Python CLIs form the core (a family of further tools in `tools/`
builds on the same SARIF contract; see the layout below):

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
├── TECHNIQUE_MAPPING.md   # MITRE ATT&CK and ATLAS adversarial technique mapping
├── STATUS.md              # append-only rollout completion log
├── README.md              # corpus-specific quick reference
├── c/  cpp/  csharp/  go/  java/  javascript/  php/  python/  rust/  solidity/  typescript/  zig/
│   └── cwe-<id>-<slug>/
│       ├── vuln_variant_1.<ext> … vuln_variant_3.<ext>
│       ├── negative_1.<ext> (and discipline negatives e.g. negative_2.<ext>)
│       ├── vuln_interproc_1.<ext> & negative_interproc_1.<ext>
│       ├── vuln_crossfile_1/ (multi-file dataflow groups)
│       └── gold.sarif.json    # generated; committed; one per language
├── csharp-aspnet/  go-gin/  java-spring/  javascript-express/  python-flask/ # framework mirrors
├── async-python/  async-javascript/  async-go/  async-csharp/              # async & event-loop depth suites
├── prompt-injection/  adversarial/  stored-injection/  crypto-jwt-ssrf/  iac-supply-chain/  concurrency-toctou/  xxe-deserialization/  sanitizer-bypass/ # companion threat suites (8)
├── x86_64-asm/  arm64-asm/  wasm/                                          # low-level assembly & binary suites
├── polyglot-microservices/                                                 # distributed cross-service microservice suite
└── sanitizers/            # 24 defensive guard samples evaluating FP pruning

apps/
└── runnable_app/          # standalone runnable multi-file HTTP app for SAST+DAST verification

mappings/
└── declared_capabilities.json # pre-registered scanner rule scopes (Bandit, Semgrep, CodeQL, Flowscope, etc.)

tools/
├── generate_gold.py       # markers → gold.sarif.json (deterministic generator)
├── evaluate_scanner.py    # gold vs. scanner SARIF → 4-tier precision/recall/F1 comparator
├── score_codeflows.py     # SARIF codeFlows / threadFlows graph fidelity scorer
├── recall_by_shape.py     # recall breakdown across single-func, interproc, cross-file
├── evaluate_sanitizers.py # sanitizer resistance and attributable FP evaluator
├── generate_dashboard.py  # interactive standalone HTML/SVG benchmark dashboard generator
├── generate_badges.py     # zero-dependency SVG & Shields.io JSON metric badge generator
├── stats.py               # Wilson CIs, Clopper-Pearson, McNemar, Fisher, bootstrap, N_eff, power
├── export_blinded.py      # comment-stripped, line-preserving, path-anonymized LLM benchmark exporter
├── run_agent_benchmark.py # multi-trial agent benchmark driver with canary token checking
├── adapt_agent_output.py  # Markdown table / JSON / text to SARIF v2.1.0 converter
├── adapt_binary_sast.py   # Ghidra / angr / Binary Ninja output to SARIF v2.1.0 adapter
├── score_fix_quality.py   # AI patch syntax integrity, sink remediation & retention scorer
├── irt_calibration.py     # Rasch 1-PL Item Response Theory JMLE difficulty & MNSQ fit calibration
├── score_injection.py     # prompt-injection obedience & susceptibility scorer
├── technique_mapping.py   # MITRE ATT&CK/ATLAS validator and matrix mapper
└── validate_technique_mapping.py # technique-mapping consistency checks

scripts/
├── remap_scanner_output.py # explicit per-scanner rule-ID to CWE remapping
├── run_scanners.sh  setup_scanners.sh  # install and run reference scanners into .scanners/
├── build_site.sh          # package the static GitHub Pages site bundle
├── run_dashboard.sh       # dashboard runner (also exposed at repo root)
├── export_audit_issues.py # audit finding export
└── sync_repo.sh           # remote sync helper

tests/                     # 566 tests, ~5s, pytest only
├── unit/                  # test-first coverage for tools' logic and site builders
├── contract/              # self-consistency, corpus-suite contracts, and 10 language-specific discipline suites
├── dast/                  # live E2E DAST exploitability test harness on ephemeral sockets
└── fixtures/              # over-flagging SARIF fixtures proving negative samples are exercised

specs/                     # Spec Kit specifications, plans, and tasks for Features 001–020

.github/workflows/         # ci.yml (tests) and benchmark.yml (benchmark matrix)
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
