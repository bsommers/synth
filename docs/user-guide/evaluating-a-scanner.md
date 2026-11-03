# Evaluating a Scanner

This page covers scoring a scanner's SARIF output against a language's gold file. Run every command
from the repository root. Use `--help` on any tool for the authoritative flag list.

## Matching rule

A scanner result is a true positive when it has the same `ruleId` as an unmatched gold finding, the
same file (paths are normalized, and anything before a `corpus/` segment is trimmed, so absolute
paths from your scanner work), and a `startLine` within `--tolerance` lines of the gold sink line.
Each gold finding matches at most once. The default tolerance is `1` line. (Older docs mention 3;
the code default is 1, so pass `--tolerance 3` explicitly if you want a looser window.)

## Basic run

```bash
python3 tools/evaluate_scanner.py \
  --gold corpus/<language>/gold.sarif.json \
  --scanner /path/to/output.sarif.json
```

Options:

| Flag | Purpose |
|---|---|
| `--tolerance N` | Line proximity window (default 1) |
| `--ci` | Add confidence intervals: Wilson intervals for precision and recall, percentile bootstrap for F1 |
| `--ci-level L` | Interval level (default 0.95) |
| `--min-n N` | Withhold point estimates when the sample size is below N |
| `--tn N` | Supply a true-negative count to enable Specificity, MCC and Youden's J |
| `--auto-tn` | Derive true negatives from the corpus `negative*` sample files (a negative file with no scanner alert is one TN). With `--ci`, also reports an MCC interval from a per-class cluster bootstrap. `--tn` overrides it. |
| `--bootstrap-iters N`, `--bootstrap-seed N` | Resamples (default 2000) and RNG seed (default 0) for the MCC interval |
| `--allow-aliases` | Accept secondary or subsumed CWE ids (for example CWE-077 and CWE-078, or CWE-119, CWE-125 and CWE-787) |
| `--manifest PATH` | Write a reproducibility manifest JSON |

Besides precision, recall and F1, the metrics block reports `Macro_Recall`, `Exact_Matches`,
`Proximate_Matches`, `Decoy_Sink_FPs` and `Unrelated_Line_FPs`. Prefer reporting the intervals
(`confidence_intervals` in the output) over bare point estimates, especially for the small threat
suites.

## Rule ids and aliases

Gold `ruleId` values are CWE ids (`CWE-089`). Two ways to align a scanner:

- Pass `--allow-aliases` for known CWE equivalences.
- Remap native rule ids to CWE ids first. For Semgrep, gosec, Flawfinder, Bandit and CodeQL there is a
  ready-made remapper:

```bash
python3 scripts/remap_scanner_output.py \
  --scanner semgrep --language python \
  --input raw.sarif.json --output mapped.sarif.json
```

(`--path-map` takes a JSON object `{staged path: corpus path}` for scanners run over a staged tree.)
For other scanners, rewrite `ruleId` yourself. Do not change the matching code.

## Recall by sample shape

Find out whether your scanner only catches the easy single-function cases:

```bash
python3 tools/recall_by_shape.py \
  --gold corpus/<language>/gold.sarif.json --scanner output.sarif.json --allow-aliases
```

It partitions recall across single-function, interprocedural and cross-file samples.

## Taint-path fidelity

Depth samples carry a `codeFlows` source-to-sink path in the gold. To give partial credit for
tracking the path:

```bash
python3 tools/score_codeflows.py --gold corpus/<language>/gold.sarif.json --scanner output.sarif.json
```

## False-positive resistance (sanitizers)

The sanitizer matrix (`corpus/sanitizers/`, 24 guard samples) measures whether a scanner wrongly flags
correctly defended code:

```bash
python3 tools/evaluate_sanitizers.py --scanner output.sarif.json [--language python] [--json]
```

The `--language` choices are `all`, `python`, `javascript`, `java`, `go`. Or run `./run_dashboard.sh sanitizers`.

## Companion threat suites

Evaluate these exactly like a language, with the suite's own gold file:

```bash
python3 tools/evaluate_scanner.py --gold corpus/crypto-jwt-ssrf/gold.sarif.json     --scanner out.sarif.json --ci   # 19 gold findings
python3 tools/evaluate_scanner.py --gold corpus/concurrency-toctou/gold.sarif.json  --scanner out.sarif.json --ci   # 10
python3 tools/evaluate_scanner.py --gold corpus/xxe-deserialization/gold.sarif.json --scanner out.sarif.json --ci   # 11
python3 tools/evaluate_scanner.py --gold corpus/sanitizer-bypass/gold.sarif.json    --scanner out.sarif.json --ci   # 15
```

With so few findings the intervals are wide; a single miss moves recall a lot, so use the CI output when
comparing tools. The prompt-injection suite has its own scorer (`tools/score_injection.py`; see
[Agent benchmarking](agent-benchmarking.md)).

## Binary and assembly suites

For `x86_64-asm`, `arm64-asm` and `wasm`, convert decompiler or binary-SAST output to SARIF first:

```bash
python3 tools/adapt_binary_sast.py --input findings.json --output report.sarif.json --tool ghidra
```

`--tool` accepts `ghidra`, `angr`, `binja` or `generic`. Then evaluate as usual.

## Scripted comparison

`./scripts/setup_scanners.sh` (once) and `./scripts/run_scanners.sh` reproduce the recorded
measurements in [`../SCANNER_COMPARISON.md`](../SCANNER_COMPARISON.md): raw and remapped SARIF land in
`.scanners/out/`, followed by overall metrics and per-shape recall per scanner and language.
