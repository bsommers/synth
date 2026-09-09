# Contract: CLI Dashboard Generator (`tools/generate_dashboard.py`)

## 1. Synopsis

```bash
python tools/generate_dashboard.py --gold <path_to_gold.sarif.json> \
  --scanner "<Name>=<path_to_scanner.sarif.json>" ["<Name2>=<path2>"] \
  [--output <path_to_output.html>] \
  [--title "<Dashboard Title>"] \
  [--tolerance <int>]
```

Alternatively, from an evaluation summary JSON report or corpus-wide baseline:

```bash
python tools/generate_dashboard.py --report-json <path_to_report.json> --output <path_to_output.html>
python tools/generate_dashboard.py --corpus-summary [--output <path_to_output.html>]
```

## 2. Arguments & Options

* `--gold`: Path to gold-standard SARIF ground truth file. Required when `--scanner` is provided.
* `--scanner`: One or more `Name=path/to/sarif` pairs representing scanner outputs to evaluate and visualize.
* `--report-json`: Pre-computed JSON report containing evaluation results (from batch runner).
* `--corpus-summary`: Generates a dashboard summarizing all 8 languages across the entire Synth synthetic corpus.
* `--output`, `-o`: Destination path for the generated HTML file. Defaults to `dashboard.html`.
* `--title`: Custom dashboard title header. Defaults to `"Synth SAST Benchmark Dashboard"`.
* `--tolerance`: Proximity line matching tolerance (default: 3).
* `--json`: Outputs the aggregated dashboard data model to stdout as JSON.

## 3. Exit Codes

* `0`: Success, dashboard HTML successfully written.
* `1`: Operational error (missing file, invalid SARIF, malformed CLI argument).
* `2`: Usage/Argument parsing error (argparse default).
