# Synth Quick-Start Cheatsheet

A quick reference for generating interactive HTML benchmark dashboards, running scanner comparisons, and evaluating false-positive resistance across the Synth corpus.

---

## Turnkey Dashboard Runner (`./run_dashboard.sh`)

The repository includes a turnkey runner script [run_dashboard.sh](../run_dashboard.sh) that automatically discovers the project's Python environment (`.venv`, `.scanners/venv`, or system Python 3) and links existing scanner results from `.scanners/out/`.

No manual virtual environment activation or long CLI paths required.

```bash
./run_dashboard.sh [command]
```

### Common Commands

| Target | Command | Output Dashboard | Description |
|---|---|---|---|
| **Python Comparison** | `./run_dashboard.sh python` | `dashboard_python.html` | Head-to-head comparison: Flowscope vs Bandit vs Semgrep vs CodeQL |
| **Corpus Baseline** | `./run_dashboard.sh corpus` | `dashboard_corpus.html` | All 12 core languages, companion mirrors, async suites, 8 companion threat suites, CWE coverage, shape distributions, ATT&CK/ATLAS mappings |
| **Go Comparison** | `./run_dashboard.sh go` | `dashboard_go.html` | Head-to-head comparison: Gosec vs Semgrep |
| **Java Comparison** | `./run_dashboard.sh java` | `dashboard_java.html` | Head-to-head comparison: Semgrep vs CodeQL |
| **C Comparison** | `./run_dashboard.sh c` | `dashboard_c.html` | Head-to-head comparison: Flawfinder vs CodeQL |
| **C++ Evaluation** | `./run_dashboard.sh cpp` | `dashboard_cpp.html` | CodeQL evaluation across C++ depth & shapes |
| **Sanitizer FP Check** | `./run_dashboard.sh sanitizers` | Terminal summary | Evaluates defensive guard resistance across 6 sanitizer categories |
| **All Dashboards** | `./run_dashboard.sh all` | `dashboard_*.html` | Generates all 6 dashboards above in one pass |
| **Help & Usage** | `./run_dashboard.sh help` | Terminal help | Displays available commands and options |

---

## Viewing Dashboards

Generated dashboards are 100% self-contained HTML files (inline CSS, SVG charts, and interactive filtering) with zero external network dependencies.

### In your browser:
Open the file directly from disk:
```bash
# On Linux
xdg-open dashboard_python.html

# On macOS
open dashboard_python.html
```
Or paste the file URL directly into any browser address bar:
```text
file:///path/to/synth/dashboard_python.html
file:///path/to/synth/dashboard_corpus.html
```

### Via a local HTTP server:
```bash
python3 -m http.server 8000
# Then browse to: http://localhost:8000/dashboard_python.html
```

---

## Custom Invocations

### Custom Output Destination
Pass a custom output filename or path as an optional argument:
```bash
./run_dashboard.sh python reports/my_python_benchmark.html
./run_dashboard.sh corpus /tmp/corpus_summary.html
```

### Custom Scanner Results
Benchmark any custom scanner SARIF against a gold standard using pass-through flags:
```bash
./run_dashboard.sh \
  --gold corpus/python/gold.sarif.json \
  --scanner Flowscope=.scanners/out/flowscope-python.sarif.json MyScanner=/path/to/myscanner.sarif \
  --title "Custom Python SAST Evaluation" \
  --output custom_dashboard.html
```

### Evaluate Sanitizer Resistance for a Specific SARIF
```bash
./run_dashboard.sh sanitizers path/to/scanner_results.sarif.json
```

---

## Underlying Tools Reference

For automation, headless CI, or custom pipelines, the individual CLI tools in `tools/` can also be executed directly:

### 1. Interactive Dashboard Generator
```bash
python tools/generate_dashboard.py \
  --gold corpus/python/gold.sarif.json \
  --scanner Flowscope=.scanners/out/flowscope-python.sarif.json Bandit=.scanners/out/bandit-python.remapped.sarif.json \
  --output dashboard.html
```

### 2. Standard Precision / Recall / F1 Comparator
```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner .scanners/out/flowscope-python.sarif.json \
  --tolerance 1 \
  --ci
```

### 3. Statistical Rigor & Uncertainty CLI
```bash
python tools/stats.py --k 35 --n 40
python tools/stats.py --mcnemar 8 2
```

### 4. Depth & Shape Recall Breakdown
```bash
python tools/recall_by_shape.py \
  --gold corpus/python/gold.sarif.json \
  --scanner .scanners/out/flowscope-python.sarif.json
```

### 5. CodeFlow Source-to-Sink Fidelity Scoring
```bash
python tools/score_codeflows.py \
  --gold corpus/python/gold.sarif.json \
  --scanner .scanners/out/flowscope-python.sarif.json
```

### 6. Sanitizer Guard Resistance Evaluation
```bash
python tools/evaluate_sanitizers.py \
  --scanner .scanners/out/flowscope-python.sarif.json
```

### 7. Blinded Corpus Exporter (For Unassisted LLM Benchmarking)
```bash
python tools/export_blinded.py \
  --corpus corpus/python \
  --out-dir /tmp/blinded_python
```

### 8. Multi-Run Agent Benchmark Driver
```bash
python tools/run_agent_benchmark.py \
  --corpus corpus/python \
  --gold corpus/python/gold.sarif.json \
  --agent-cmd "my_agent --dir {corpus_dir} > {out_file}" \
  --runs 3
```

### 9. Fix-Quality and Patch Scorer
```bash
python tools/score_fix_quality.py \
  --original app.py \
  --patched app_fixed.py \
  --line 42 \
  --cwe CWE-089
```

### 10. Rasch IRT Difficulty Calibration
```bash
python tools/irt_calibration.py \
  --matrix /path/to/response_matrix.json \
  --out /path/to/calibration_report.json
```

### 11. Adapt Binary SAST Outputs (Ghidra / angr / Binary Ninja)
```bash
python tools/adapt_binary_sast.py \
  --input findings.json \
  --output report.sarif.json \
  --tool ghidra
```

### 12. Full Test Suite Execution
```bash
python -m pytest tests/ -v  # 566 tests passing
```


