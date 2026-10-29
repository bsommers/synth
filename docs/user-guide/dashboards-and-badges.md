# Dashboards and Badges

All outputs are self-contained (inline CSS and SVG, no network access needed).

## Turnkey runner

```bash
./run_dashboard.sh corpus      # multi-language corpus baseline  -> dashboard_corpus.html
./run_dashboard.sh python      # multi-scanner comparison        -> dashboard_python.html
./run_dashboard.sh sanitizers  # sanitizer FP-resistance summary (terminal)
./run_dashboard.sh all         # every dashboard
./run_dashboard.sh help
```

Other presets: `go`, `java`, `c`, `cpp`, `javascript`. The runner picks a Python interpreter itself
(`.venv`, then `.scanners/venv`, then `python3`). Comparison presets include a scanner only when its output file
exists in `.scanners/out/` (for example `bandit-python.remapped.sarif.json`), so produce scanner output
first (see [Evaluating a scanner](evaluating-a-scanner.md#scripted-comparison)). The `corpus` preset needs no scanner results.

Custom invocation:

```bash
./run_dashboard.sh --gold corpus/python/gold.sarif.json \
  --scanner MyTool=out/mytool-python.sarif.json -o custom.html
```

## Direct generator

```bash
# Scanner comparison for one language (repeat/extend --scanner for more tools)
python3 tools/generate_dashboard.py --gold corpus/python/gold.sarif.json \
  --scanner ToolA=a.sarif.json ToolB=b.sarif.json -o dashboard.html --title "Python"

# Whole-corpus summary
python3 tools/generate_dashboard.py --corpus-summary --corpus-dir corpus -o dashboard_corpus.html
```

`--scanner` takes `Name=path` or just `path`. Other flags: `--report-json` (use a precomputed evaluation
report), `--output-dir` (write `index.html` into a directory), `--tolerance` (default 1) and `--json` (print the
aggregated data model to stdout instead of rendering).

## Badges

```bash
python3 tools/generate_badges.py --corpus-dir corpus --scanners-dir .scanners/out \
  --output-dir site/badges --format all --include-ci
```

`--format` is `svg`, `json` (Shields.io endpoint files), `markdown` or `all` (default). `--include-ci` adds
confidence-interval badges. Defaults: `--corpus-dir corpus`, `--scanners-dir .scanners/out`, `--output-dir badges`.
Scanner badges (F1, precision, recall, resilience) only appear for scanner outputs present in `--scanners-dir`.

## Static site bundle (GitHub Pages)

```bash
./scripts/build_site.sh --output-dir site
```

Builds `site/index.html` (corpus dashboard), per-language `dashboard_<lang>.html` for languages that have scanner
results in `--scanners-dir`, and `site/badges/`. Options: `--corpus-dir`, `--scanners-dir`, `-h`.

## Viewing

Open the HTML file directly (`xdg-open dashboard_corpus.html` on Linux, `open` on macOS), or serve a folder with
`python3 -m http.server -d site 8000`.

## Generated files are outputs

`dashboard_*.html` and `site/` are regenerated artifacts. Rebuild them after changing the corpus or scanner
outputs instead of editing them by hand.
