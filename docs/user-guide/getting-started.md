# Getting Started

Goal: go from a fresh clone to a scored scanner run in about five minutes.

## Prerequisites

- Python 3.11 or newer (CI runs 3.11 to 3.14). The examples use `python3`; use `python` if that is
  what your environment provides.
- `pytest` (only for running the test suite): `pip install pytest`.
- A scanner that can emit SARIF v2.1.0. Synth does not run scanners for you; it only compares their
  output to ground truth. (Optional helpers: `./scripts/setup_scanners.sh` installs pinned Semgrep,
  Bandit, Flawfinder and gosec into the gitignored `.scanners/` directory.)

No `pip install` is needed to run the tools themselves.

## 1. Clone and verify

```bash
git clone https://github.com/bsommers/synth.git
cd synth
python3 -m pytest tests/ -q
```

Expect `557 passed` in roughly 5 to 6 seconds.

## 2. Look at the corpus

```bash
ls corpus
ls corpus/python/cwe-089-sql-injection
```

Each class directory holds vulnerable variants (`vuln_variant_N.<ext>`), safe counterparts
(`negative_N.<ext>`), and, for data-flow classes, depth samples (`vuln_interproc_N.<ext>`,
`vuln_crossfile_N/`, `negative_interproc_N.<ext>`). The filename tells you the difficulty shape.

The ground truth for a language is `corpus/<language>/gold.sarif.json`; each finding's `ruleId` is a
CWE id such as `CWE-089`, and its location is the sink line.

## 3. Prove the harness works (self-check)

Scoring the gold file against itself must give perfect precision and recall:

```bash
python3 tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner corpus/python/gold.sarif.json
```

The JSON on stdout contains `metrics` (`True_Positives`, `Precision`, `Recall`, `F1_Score`, ...) and
`config` (`Line_Tolerance`, `Total_Ground_Truth`, `Total_Scanner_Alerts`). For python the gold has 50
findings, and the self-check reports `Precision` and `Recall` of `1.0`.

## 4. Score your scanner

1. Run your scanner against `corpus/<language>/` and write SARIF v2.1.0 to a file, for example
   `out/mytool-python.sarif.json`.
2. Evaluate:

```bash
python3 tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner out/mytool-python.sarif.json \
  --ci --allow-aliases
```

3. If your scanner uses vendor rule ids instead of CWE ids, see
   [Evaluating a scanner](evaluating-a-scanner.md#rule-ids-and-aliases).

## Next steps

- Deeper scoring options: [Evaluating a scanner](evaluating-a-scanner.md)
- Benchmarking an LLM or agent: [Agent benchmarking](agent-benchmarking.md)
- Visual reports: [Dashboards and badges](dashboards-and-badges.md)
- Something failed: [Troubleshooting](troubleshooting.md)
