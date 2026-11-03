<p align="center"><img src="../assets/brand/mark-512.png" alt="Synth logo" width="96"></p>

# Using Synth

This page is for someone who wants to **benchmark a scanner** against the corpus. If you want to
add or edit corpus samples, see [CORPUS](./CORPUS.md) instead. If you want to work on the tooling
itself, see [DEVELOPMENT](./DEVELOPMENT.md). For a copy-pasteable reference of common commands and
turnkey dashboard generators, see the [Quick-Start Cheatsheet](./QUICKSTART_CHEATSHEET.md). For the
complete, task-oriented guide, see the [User Guide](./user-guide/README.md).

## Prerequisites

- Python 3.11+ on `PATH` (stdlib only — no `pip install` needed to run the tools themselves).
- A SARIF v2.1.0-emitting scanner for whichever language(s) you're evaluating, run separately.
  Synth doesn't run scanners for you — it only compares SARIF output.

## 1. Point your scanner at the corpus

Run your scanner against `corpus/<language>/` (e.g. `corpus/python/`) however that scanner is
normally invoked, and have it write SARIF v2.1.0 output to a file. Consult your scanner's own
docs for its SARIF output flag.

## 2. Score it against the gold standard

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner /path/to/your_scanner_output.sarif.json
```

Output (JSON to stdout):

```json
{
  "metrics": {
    "True_Positives": 35,
    "False_Positives": 4,
    "False_Negatives": 2,
    "Precision": 0.8974,
    "Recall": 0.9459,
    "F1_Score": 0.9211
  },
  "config": {
    "Line_Tolerance": 1,
    "Total_Ground_Truth": 37,
    "Total_Scanner_Alerts": 39
  }
}
```

The real output also includes `Macro_Recall` and match-tier counts (`Exact_Matches`,
`Proximate_Matches`, `Decoy_Sink_FPs`, `Unrelated_Line_FPs`), omitted above for brevity.

Useful flags:

| Flag | Effect |
|---|---|
| `--ci` / `--ci-level` | Add 95% (Wilson / Clopper-Pearson, bootstrap for F1) confidence intervals |
| `--min-n` | Withhold point estimates below a minimum sample size |
| `--tn` | Supply a true-negative count to enable Specificity, MCC, and Youden's J |
| `--auto-tn` | Derive true negatives from the corpus `negative*` sample files (a negative file with no scanner alert is one TN). With `--ci`, also reports an MCC interval from a per-class cluster bootstrap. `--tn` overrides it. |
| `--bootstrap-iters N`, `--bootstrap-seed N` | Resamples (default 2000) and RNG seed (default 0) for the MCC interval |
| `--allow-aliases` | Accept secondary/subsumed CWE aliases (e.g. CWE-077/078, CWE-119/125/787) |
| `--manifest` | Write a reproducibility execution manifest JSON |

Full CLI reference: [`contracts/cli-evaluate.md`](../specs/001-java-go-python-corpus/contracts/cli-evaluate.md).

### Matching rule

A scanner finding counts as a match (True Positive) when it has the same `ruleId` and file `uri`
as an unmatched gold finding, and its `region.startLine` is within `--tolerance` lines (default
`1`) of the gold finding's line. Each gold finding can be matched at most once. See
[`contracts/cli-evaluate.md`](../specs/001-java-go-python-corpus/contracts/cli-evaluate.md) for
the exact algorithm.

### Rule ID alignment

Gold findings use CWE IDs as `ruleId` (e.g. `CWE-089`). If your scanner reports its own rule IDs
(e.g. a vendor-specific code), you'll need to remap its SARIF output's `ruleId` fields to the
matching CWE ID before running the comparator. The comparator does not do this mapping itself;
`scripts/remap_scanner_output.py --scanner <name> --language <lang> --input raw.sarif.json --output remapped.sarif.json`
provides explicit per-scanner rules for the scanners measured so far (see
[Principle V](../.specify/memory/constitution.md#v-standards-compliant-explicit-extension): any
taxonomy normalization must be explicit, never hardcoded into the matching loop).

## 3. Interpret the result

- **Precision** — of everything the scanner flagged, what fraction was real (a gold-annotated
  vulnerability)?
- **Recall** — of everything actually vulnerable in the corpus, what fraction did the scanner
  catch?
- **F1** — the harmonic mean of the two; a single summary number.

A perfect scanner run against the corpus's own `gold.sarif.json` (as both `--gold` and
`--scanner`) always yields `Precision == Recall == 1.0` — that's the self-consistency guarantee
every language corpus is validated against. If you ever see less than that from the corpus
evaluating against itself, something is broken — see
[DEVELOPMENT](./DEVELOPMENT.md#troubleshooting).

## 4. Go further

| Goal | Tool |
|---|---|
| Recall by sample shape (single-function / interprocedural / cross-file) | `tools/recall_by_shape.py --gold ... --scanner ...` |
| Taint-flow fidelity from SARIF `codeFlows` | `tools/score_codeflows.py --gold ... --scanner ...` |
| Sanitizer / false-positive resistance | `tools/evaluate_sanitizers.py` |
| Prompt-injection susceptibility | `tools/score_injection.py` |
| ATT&CK / ATLAS aggregation | `tools/technique_mapping.py --validate` |
| Binary SAST / decompiler output to SARIF | `tools/adapt_binary_sast.py --input findings.json --output report.sarif.json --tool ghidra` |
| LLM / agent benchmarking | `tools/export_blinded.py`, `tools/adapt_agent_output.py`, `tools/run_agent_benchmark.py --runs 3`, `tools/score_fix_quality.py`, `tools/irt_calibration.py` |
| HTML dashboards and badges | `./run_dashboard.sh corpus`, `tools/generate_badges.py` |

Each tool's `--help` lists its full options; see the [User Guide](./user-guide/README.md) for worked examples.

## Per-language corpus status

All 12 source languages plus the x86_64-asm, arm64-asm, and wasm suites are marked complete in
[`corpus/STATUS.md`](../corpus/STATUS.md); only complete entries have full, validated coverage. See [`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md) for exactly which vulnerability
classes each language covers.

## Full walkthrough

For a step-by-step guide that also covers regenerating the gold file and validating a corpus
change, see [`specs/001-java-go-python-corpus/quickstart.md`](../specs/001-java-go-python-corpus/quickstart.md).
