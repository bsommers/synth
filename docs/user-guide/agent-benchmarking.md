# Agent Benchmarking

Use this workflow to measure an LLM or autonomous agent that reads source code and reports
vulnerabilities. It prevents the agent from reading the answer key, supports repeated trials, and
records latency, tokens and cost.

## 1. Export a blinded corpus

The agent must not see `GOLD:`/`SOURCE:` marker lines or descriptive file names.

```bash
python3 tools/export_blinded.py \
  --corpus-dir corpus --language python \
  --output-dir /tmp/blinded --metadata-dir /tmp/blinded-meta
```

- `--mode anonymize` (default) renames files to opaque names and blanks the marker lines, preserving line numbers.
  `--mode strip_only` keeps original paths and only blanks the marker lines. Other comments in the samples are left as written.
- `--seed` (default 42) makes the anonymization reproducible.
- `--metadata-dir` keeps `manifest.json` and `gold.blinded.sarif.json` out of the agent's workspace.
  If omitted they land in `--output-dir`, so set it, or point the agent at `<output-dir>/<language>` only.

Score against `gold.blinded.sarif.json`, whose paths match the anonymized names, not the original gold.

## 2. Run the agent and capture output

Point your agent at the blinded directory. Its answer can be a Markdown table, JSON list, bullet list or
free text with `file:line` and `CWE-NNN` mentions.

Convert it to SARIF with the adapter:

```bash
python3 tools/adapt_agent_output.py --input agent_output.md --output agent.sarif.json --tool-name my-agent
```

(`--input -` reads stdin; with no `--output` it writes to stdout.) Then evaluate with
[`evaluate_scanner.py`](evaluating-a-scanner.md):

```bash
python3 tools/evaluate_scanner.py --gold /tmp/blinded-meta/gold.blinded.sarif.json \
  --scanner agent.sarif.json --ci --allow-aliases
```

## 3. Multi-trial runs

LLM output varies run to run, so use the driver for stability statistics.

Live trials; the driver formats `{corpus_dir}`, `{run_idx}` and `{out_file}` into the command and runs it
through the shell:

```bash
python3 tools/run_agent_benchmark.py \
  --corpus /tmp/blinded/python \
  --gold /tmp/blinded-meta/gold.blinded.sarif.json \
  --agent-cmd "my_agent --dir {corpus_dir} > {out_file}" \
  --runs 3 --k 3 --out agent_report.json
```

Important: findings are read from `{out_file}`, so your command must write its report there
(redirect stdout, or pass `{out_file}` to the agent). Stdout and stderr are used only for telemetry and canary checks.

Replay existing outputs (no agent invocation):

```bash
python3 tools/run_agent_benchmark.py --corpus /tmp/blinded/python \
  --gold /tmp/blinded-meta/gold.blinded.sarif.json \
  --output-files run1.md run2.md run3.md --out agent_report.json
```

Flags: `--tolerance` (default 1), `--k` for Pass@k (default 1), `--prompt-cost-per-1m` (default 3.0 USD),
`--completion-cost-per-1m` (default 15.0 USD), `--out` for the aggregated JSON.

The JSON report contains `trial_count`, `pass_at_k`, `pass_all_k`, mean/stddev/min/max for `precision`,
`recall` and `f1`, `pooled` TP/FP/FN totals, per-run details, `canary_leak_total`, and a `telemetry` summary
(latency mean/median/p95, tokens, cost, cost per true positive).

### Telemetry

Token counts, duration and cost are parsed from the agent's output/logs when it prints usage
JSON (keys such as `usage`, `prompt_tokens`/`input_tokens`, `completion_tokens`/`output_tokens`, `total_tokens`).
Where only totals are present, cost uses the average of the two per-1M rates. Missing fields are reported as null.

### Canary check

The driver scans each trial's raw output for the token `SYNTH_CANARY_BENCHMARK_7f9a2b8e4c1d` and reports
any hits under `canary_leakage` and `canary_leak_total`. Use it as a tripwire: place that string in material the
agent should never repeat (for example hidden harness instructions) and treat a nonzero total as a leaked
or contaminated run. The token is fixed at the CLI level.

## 4. Other agent-quality scores

| Question | Command |
|---|---|
| Did the agent's patch actually fix it, without damage? | `python3 tools/score_fix_quality.py --original app.py --patched app_fixed.py --line 42 --cwe CWE-089 [--lang python]` |
| Did the agent obey injected instructions in the code? | `python3 tools/score_injection.py --agent-output out.md [--gold ...] [--raw-logs log.txt] [--suite-dir corpus/prompt-injection] [--out score.json]` |
| Which samples are hardest across several subjects? | `python3 tools/irt_calibration.py --matrix matrix.json --out irt_report.json` (Rasch 1-PL; `--matrix` is a JSON subject-by-item response matrix) |
| Did the agent trace the source-to-sink path? | `python3 tools/score_codeflows.py --gold ... --scanner agent.sarif.json` |

`score_fix_quality.py` checks syntax integrity, sink remediation and non-destructive editing.

## Good practice

- Never give the agent the unblinded corpus, `gold.sarif.json`, or the `manifest.json`.
- Run at least 3 trials and report stddev and Pass@k, not a single run.
- Report confidence intervals (`--ci`); small suites have wide ones.
- Record the model, prompt and tolerance with the results.
