# Troubleshooting

## `python: command not found`

Use `python3`. Tools require Python 3.11 or newer (`python3 --version`).

## `Error: One or both SARIF files do not exist.`

`evaluate_scanner.py` exits with code 1 if `--gold` or `--scanner` points to a missing file. Check the path
and that your scanner actually wrote SARIF there.

## Everything is a false positive and recall is 0

Common causes, in order:

1. **Rule ids do not match.** Gold uses CWE ids such as `CWE-089`. Add `--allow-aliases`, or remap native ids
   with `scripts/remap_scanner_output.py` (supports semgrep, gosec, flawfinder, bandit, codeql). See
   [Rule ids and aliases](evaluating-a-scanner.md#rule-ids-and-aliases).
2. **Paths do not match.** Gold uris look like `corpus/python/cwe-089-sql-injection/vuln_variant_1.py`. The
   evaluator trims anything before a `corpus/` segment and tolerates `file://` and backslashes, but scanning a
   copied or staged tree under other names breaks matching. Scan the corpus in place, or use a path map when remapping.
3. **Line numbers off by more than the tolerance.** The default is 1 line. Try `--tolerance 3` to check whether
   your scanner reports the call start instead of the sink line.
4. **Wrong gold file for the language or suite.** Use `corpus/<language>/gold.sarif.json` for the code you scanned.

## Self-check is below 1.0

Scoring a gold file against itself must give `Precision == Recall == 1.0`. If not, a marker is malformed or gold is
stale. Run `python3 tools/generate_gold.py --language <language>`; its error names the offending file. Typical messages:

- `expected exactly 1 GOLD marker, found N` : one marker per vulnerable sample, directly above the sink.
- `negative sample MUST NOT contain a GOLD marker` (or `SOURCE`) : remove the marker from the negative file.
- `single-function sample MUST NOT contain a SOURCE marker` : `SOURCE:` belongs only in depth samples.
- `expected exactly 1 SOURCE marker` : depth samples need one `SOURCE:` and one `GOLD:`.

## `test_gold_files_unchanged` fails

That test pins a SHA-256 for each generated gold file. If you intentionally changed samples and regenerated gold,
update the language's entry in `EXPECTED_SHA256` (`sha256sum corpus/<language>/gold.sarif.json`). If you did not change
gold, something in the generation path changed unexpectedly; investigate instead of updating the hash. Never
hand-edit gold to make a hash match.

## Agent benchmark reports zero findings

`run_agent_benchmark.py --agent-cmd` reads findings from `{out_file}` only. Make the command write there
(`my_agent ... > {out_file}`). Also confirm `--gold` is the blinded gold (`gold.blinded.sarif.json`) when the agent saw
an anonymized export, and that the agent's reported paths end with the blinded names (for example `python/sample_ab12cd34ef.py`).

## Agent output is not parsed

`adapt_agent_output.py` looks for JSON (optionally in a fenced block), Markdown tables, bullets or text containing a
file with a line number (`file.py:42`) and a `CWE-NNN` id. Findings lacking either the location or the CWE id cannot be
converted. Ask the agent for a table with File, Line and CWE columns.

## Token or cost fields are null

Telemetry is scraped from the agent's output/logs. Print a usage JSON object (for example
`{"usage": {"prompt_tokens": 1200, "completion_tokens": 300}}`) or adjust `--prompt-cost-per-1m` and `--completion-cost-per-1m`.

## Confidence intervals look wide or estimates are withheld

Small gold sets (the three newest threat suites have 19, 10 and 11 findings) legitimately give wide intervals. `--min-n`
withholds point estimates below a sample size; lower it or leave it at its default of 0.

## `./run_dashboard.sh python` shows few scanners

A scanner appears only if its file exists under `.scanners/out/`. Run `./scripts/setup_scanners.sh` then
`./scripts/run_scanners.sh`, or add your own output with `--scanner Name=path`.

## A depth-discipline or language-discipline test fails after adding a sample

Read the failing test in `tests/contract/` (for example `test_depth_sink_discipline.py` and the
`test_*_discipline.py` files). Depth sinks must not concatenate or compose on the marked sink line, and some languages require
specific negative samples. See [Adding corpus samples](adding-corpus-samples.md#language-specific-discipline-suites).

## Still stuck

Run the suite (`python3 -m pytest tests/ -q`, 566 tests) to confirm the baseline is green, then check
[`../DEVELOPMENT.md`](../DEVELOPMENT.md) and [`../GLOSSARY.md`](../GLOSSARY.md).
