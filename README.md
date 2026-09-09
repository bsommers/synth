# Synth

A synthetic vulnerability corpus and gold-standard SARIF evaluation harness for benchmarking SAST
(static application security testing) scanners — objectively, reproducibly, with a ground truth
small enough to read end to end.

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner /path/to/your_scanner_output.sarif.json
```

```json
{
  "metrics": {
    "True_Positives": 35, "False_Positives": 4, "False_Negatives": 2,
    "Precision": 0.8974, "Recall": 0.9459, "F1_Score": 0.9211
  }
}
```

## Documentation

| Page | For |
|---|---|
| [**PURPOSE**](docs/PURPOSE.md) | Why this project exists, and the principles behind its design |
| [**USING**](docs/USING.md) | Benchmarking a scanner against the corpus |
| [**QUICKSTART_CHEATSHEET**](docs/QUICKSTART_CHEATSHEET.md) | Turnkey commands, interactive dashboards, and CLI reference |
| [**ARCHITECTURE**](docs/ARCHITECTURE.md) | How the corpus and harness fit together |
| [**CORPUS**](docs/CORPUS.md) | Adding or editing vulnerability samples |
| [**DEVELOPMENT**](docs/DEVELOPMENT.md) | Working on the tooling, running tests, the Spec Kit workflow |
| [**SCANNER_COMPARISON**](docs/SCANNER_COMPARISON.md) | A worked example benchmarking real scanners (Semgrep, Bandit, gosec) against the corpus |
| [**BENCHMARK_REPORT**](docs/BENCHMARK_REPORT.md) | Comprehensive real-scanner report covering baseline metrics, depth degradation, flow fidelity, and ATT&CK/ATLAS mappings |
| [**GLOSSARY**](docs/GLOSSARY.md) | Definitions of terms and acronyms used throughout (SARIF, CWE, TP/FP/FN, etc.) |
| [**EXPLAINER_SCRIPT**](docs/EXPLAINER_SCRIPT.md) | Outline script for an explainer video introducing the project |

Governance: [project constitution](.specify/memory/constitution.md) (principles every change is
checked against). Design record: [`specs/001-java-go-python-corpus/`](specs/001-java-go-python-corpus/)
(spec, plan, research, data model, contracts, quickstart — the *why* behind everything here),
[`specs/002-rust-corpus/`](specs/002-rust-corpus/),
[`specs/003-zig-corpus/`](specs/003-zig-corpus/), and
[`specs/004-c-corpus/`](specs/004-c-corpus/) for the Rust, Zig, and C rollouts, and
[`specs/005-interprocedural-depth/`](specs/005-interprocedural-depth/) and
[`specs/006-depth-all-languages/`](specs/006-depth-all-languages/) for inter-procedural and
cross-file sample depth.

## Status

| Language | Classes | Status | Depth samples |
|---|---|---|---|
| Java | 20 | ✅ complete | ✅ inter-procedural + cross-file |
| Go | 20 | ✅ complete | ✅ inter-procedural + cross-file |
| Python | 17 | ✅ complete | ✅ inter-procedural + cross-file |
| Rust | 23 | ✅ complete | ✅ inter-procedural + cross-file |
| Zig | 23 | ✅ complete | ✅ inter-procedural + cross-file |
| C | 23 | ✅ complete | ✅ inter-procedural + cross-file |

**Depth samples** separate scanners that genuinely follow data across function and file boundaries
from those that only pattern-match a sink — now covering all six languages.
`tools/recall_by_shape.py` reports recall per shape — see
[SCANNER_COMPARISON](docs/SCANNER_COMPARISON.md#analysis-depth-recall-by-sample-shape), which also
publishes what this design deliberately cannot distinguish.

See [`corpus/STATUS.md`](corpus/STATUS.md) for the authoritative, dated record and
[`corpus/TAXONOMY.md`](corpus/TAXONOMY.md) for exactly which CWE Top 25 classes each language
covers.

## Quick start

```bash
pip install pytest          # only dependency; the tools themselves are stdlib-only
python -m pytest tests/ -v  # 213 tests: comparator + generator unit tests, self-consistency per
                             # language, gold-file regression pins, flow-fidelity & technique mapping tests,
                             # and four false-positive-discipline suites — Rust's unsafe-boundary, Zig's
                             # safety-boundary, C's dangerous-function (banned-by-name) axis, and
                             # Python's path-sanitized depth axis
```

Then see [USING](docs/USING.md) to benchmark a scanner, or
[`specs/001-java-go-python-corpus/quickstart.md`](specs/001-java-go-python-corpus/quickstart.md)
for the full runnable validation walkthrough.

## License

[Apache License 2.0](LICENSE).
