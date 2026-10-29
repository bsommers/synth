```text
 ______________________________________________________________________________
|   _____ __   __ _   _ _____ _   _                                            |
|  / ____|\ \ / /| \ | |_   _| | | |                                           |
| | (___   \ V / |  \| | | | | |_| |   ... [ S Y N T H ] ...                   |
|  \___ \   | |  | . ` | | | |  _  |   >> SYNTHETIC SAST BENCHMARK CORPUS      |
|  ____) |  | |  | |\  | | | | | | |   >> GOLD SARIF EVALUATION HARNESS        |
| |_____/   |_|  |_| \_| |_| |_| |_|   >> OBJECTIVE * GROUND TRUTH * AUDITABLE |
|______________________________________________________________________________|
 \============================================================================/
```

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
    "Precision": 0.8974, "Recall": 0.9459, "F1_Score": 0.9211  // plus Macro_Recall, match tiers, optional --ci intervals
  }
}
```

## Documentation

| Page | For |
|---|---|
| [**PURPOSE**](docs/PURPOSE.md) | Why this project exists, and the principles behind its design |
| [**USER GUIDE**](docs/user-guide/README.md) | Full user guide: installation, running, evaluating, and interpreting benchmarks |
| [**USING**](docs/USING.md) | Benchmarking a scanner against the corpus |
| [**QUICKSTART_CHEATSHEET**](docs/QUICKSTART_CHEATSHEET.md) | Turnkey commands, interactive dashboards, and CLI reference |
| [**ARCHITECTURE**](docs/ARCHITECTURE.md) | How the corpus and harness fit together |
| [**CORPUS**](docs/CORPUS.md) | Adding or editing vulnerability samples |
| [**DEVELOPMENT**](docs/DEVELOPMENT.md) | Working on the tooling, running tests, the Spec Kit workflow |
| [**SCANNER_COMPARISON**](docs/SCANNER_COMPARISON.md) | A worked example benchmarking real scanners (Semgrep, Bandit, gosec) against the corpus |
| [**BENCHMARK_REPORT**](docs/BENCHMARK_REPORT.md) | Comprehensive real-scanner report covering baseline metrics, depth degradation, flow fidelity, and ATT&CK/ATLAS mappings |
| [**CHANGELOG**](docs/CHANGELOG.md) | Release history, feature versions, and milestone changelog |
| [**EXPANSION_PLAN**](docs/EXPANSION_PLAN.md) | Master strategic roadmap and execution plan for corpus expansion |
| [**CONCURRENCY_TOCTOU_SUITE**](docs/CONCURRENCY_TOCTOU_SUITE.md) | Concurrency, filesystem TOCTOU, and shared-state race condition companion suite guide |
| [**XXE_DESERIALIZATION_SUITE**](docs/XXE_DESERIALIZATION_SUITE.md) | XML external entities, entity expansion, and unsafe deserialization suite guide |
| [**SANITIZER_BYPASS_SUITE**](docs/SANITIZER_BYPASS_SUITE.md) | Flawed-vs-flawless sanitizer bypass matrix (single-pass path strip, unanchored redirect regex, incomplete XSS blacklist) suite guide |
| [**CRYPTO_JWT_SSRF_SUITE**](docs/CRYPTO_JWT_SSRF_SUITE.md) | Cryptographic misuse, weak hash/PRNG, JWT validation, and SSRF bypass companion suite guide |
| [**ASYNC_EVENT_LOOP_TAINT_TRACKING**](docs/ASYNC_EVENT_LOOP_TAINT_TRACKING.md) | Technical reference guide on why SAST scanners fail on async/await, promises, and channels |
| [**EXPLAINER_VIDEO_NOTEBOOK**](docs/EXPLAINER_VIDEO_NOTEBOOK.md) | 10-minute deep dive video/audio overview script optimized for Gemini Notebook / NotebookLM |
| [**PRESENTATION_SLIDE_DECK_NOTEBOOK**](docs/PRESENTATION_SLIDE_DECK_NOTEBOOK.md) | 28-slide comprehensive presentation deck source with diagrams, tables, and speaker notes |
| [**GLOSSARY**](docs/GLOSSARY.md) | Definitions of terms and acronyms used throughout (SARIF, CWE, TP/FP/FN, etc.) |
| [**EXPLAINER_SCRIPT**](docs/EXPLAINER_SCRIPT.md) | Outline script for an explainer video introducing the project |

Governance: [project constitution](.specify/memory/constitution.md) (principles every change is
checked against). Design record: [`specs/001-java-go-python-corpus/`](specs/001-java-go-python-corpus/)
(spec, plan, research, data model, contracts, quickstart — the *why* behind everything here),
[`specs/002-rust-corpus/`](specs/002-rust-corpus/),
[`specs/003-zig-corpus/`](specs/003-zig-corpus/),
[`specs/004-c-corpus/`](specs/004-c-corpus/),
[`specs/005-interprocedural-depth/`](specs/005-interprocedural-depth/),
[`specs/006-depth-all-languages/`](specs/006-depth-all-languages/),
[`specs/007-codeflows-partial-credit/`](specs/007-codeflows-partial-credit/),
[`specs/008-cpp-corpus/`](specs/008-cpp-corpus/),
[`specs/009-javascript-corpus/`](specs/009-javascript-corpus/),
[`specs/010-framework-mirrors/`](specs/010-framework-mirrors/),
[`specs/011-sanitizer-matrix/`](specs/011-sanitizer-matrix/),
[`specs/012-benchmark-dashboard/`](specs/012-benchmark-dashboard/),
[`specs/013-csharp-corpus/`](specs/013-csharp-corpus/),
[`specs/014-aspnet-mirror/`](specs/014-aspnet-mirror/),
[`specs/015-ci-benchmark-matrix/`](specs/015-ci-benchmark-matrix/),
[`specs/016-typescript-corpus/`](specs/016-typescript-corpus/),
[`specs/017-php-corpus/`](specs/017-php-corpus/),
[`specs/018-solidity-corpus/`](specs/018-solidity-corpus/),
[`specs/019-async-event-loop-depth/`](specs/019-async-event-loop-depth/), and
[`specs/020-advanced-taint-dimensions/`](specs/020-advanced-taint-dimensions/) (spec stage).

## Status

Synth covers **15 languages**: 12 source-language corpora (below) plus three low-level binary suites
(`corpus/x86_64-asm/`, `corpus/arm64-asm/`, `corpus/wasm/`).

| Language | Classes | Status | Depth samples |
|---|---|---|---|
| Java | 20 | ✅ complete | ✅ inter-procedural + cross-file |
| Go | 20 | ✅ complete | ✅ inter-procedural + cross-file |
| Python | 17 | ✅ complete | ✅ inter-procedural + cross-file |
| Rust | 23 | ✅ complete | ✅ inter-procedural + cross-file |
| Zig | 23 | ✅ complete | ✅ inter-procedural + cross-file |
| C | 23 | ✅ complete | ✅ inter-procedural + cross-file |
| C++ | 23 | ✅ complete | ✅ inter-procedural + cross-file |
| JavaScript | 17 | ✅ complete | ✅ inter-procedural + cross-file |
| C# | 20 | ✅ complete | ✅ inter-procedural + cross-file |
| TypeScript | 17 | ✅ complete | ✅ inter-procedural + cross-file |
| PHP | 17 | ✅ complete | ✅ inter-procedural + cross-file |
| Solidity | 10 | ✅ complete | ✅ inter-procedural + cross-file |

### Companion Framework Mirrors, Async Suites & Defensive Matrices

- **Asynchronous & Event-Loop Depth Suites** ([`specs/019-async-event-loop-depth`](specs/019-async-event-loop-depth/)): Dedicated async depth suites testing coroutines, promises, channels, and event loops across Python (`corpus/async-python/`), JavaScript/TypeScript (`corpus/async-javascript/`), Go (`corpus/async-go/`), and C# (`corpus/async-csharp/`).
- **Companion Threat Suites (8)**: Modern threat surfaces and emerging weakness patterns: Prompt Injection (`corpus/prompt-injection/`), Adversarial Distraction (`corpus/adversarial/`), Stored Injection (`corpus/stored-injection/`), Polyglot Crypto / JWT / SSRF ([`docs/CRYPTO_JWT_SSRF_SUITE.md`](docs/CRYPTO_JWT_SSRF_SUITE.md) in `corpus/crypto-jwt-ssrf/`), Infrastructure-as-Code (`corpus/iac-supply-chain/`), Concurrency / TOCTOU ([`docs/CONCURRENCY_TOCTOU_SUITE.md`](docs/CONCURRENCY_TOCTOU_SUITE.md) in `corpus/concurrency-toctou/`), XXE / Deserialization ([`docs/XXE_DESERIALIZATION_SUITE.md`](docs/XXE_DESERIALIZATION_SUITE.md) in `corpus/xxe-deserialization/`), and Flawed-vs-Flawless Sanitizer Bypass ([`docs/SANITIZER_BYPASS_SUITE.md`](docs/SANITIZER_BYPASS_SUITE.md) in `corpus/sanitizer-bypass/`).
- **Framework-Annotated Mirrors** ([`specs/010-framework-mirrors`](specs/010-framework-mirrors/), [`specs/014-aspnet-mirror`](specs/014-aspnet-mirror/)): Companion web entrypoint suites for enterprise SAST/DAST benchmarking (`corpus/python-flask/`, `corpus/javascript-express/`, `corpus/java-spring/`, `corpus/go-gin/`, `corpus/csharp-aspnet/`).
- **Low-Level Assembly & Polyglot Suites**: Binary-SAST corpora for x86_64 and ARM64 assembly and WebAssembly WAT (`corpus/x86_64-asm/`, `corpus/arm64-asm/`, `corpus/wasm/`; scorable via `tools/adapt_binary_sast.py` for Ghidra / angr / Binary Ninja output), plus a multi-service Python/Go/Node/Java distributed suite (`corpus/polyglot-microservices/`).
- **Advanced Sanitizer & Defensive Guard Matrix** ([`specs/011-sanitizer-matrix`](specs/011-sanitizer-matrix/)): 24 defensive idiom samples across Python, JS, Java, and Go evaluating sanitizer resistance and false-positive pruning.
- **AI Agent Evaluation Tooling**: Blinded corpus export (`tools/export_blinded.py`), multi-trial driver with canary checks, latency/token/cost telemetry (`tools/run_agent_benchmark.py`), agent-output adapter (`tools/adapt_agent_output.py`), fix-quality scorer (`tools/score_fix_quality.py`), and Rasch IRT difficulty calibration (`tools/irt_calibration.py`).
- **Interactive Benchmark Dashboard Generator** ([`specs/012-benchmark-dashboard`](specs/012-benchmark-dashboard/)): Turnkey HTML/CSS/SVG dashboard generator (`tools/generate_dashboard.py` and `run_dashboard.sh`).
- **Automated CI Benchmark Matrix & Badges** ([`specs/015-ci-benchmark-matrix`](specs/015-ci-benchmark-matrix/)): Zero-dependency SVG/JSON metric badge generator (`tools/generate_badges.py`), static site packager (`scripts/build_site.sh`), and GitHub Actions benchmark workflows.

**Depth samples** separate scanners that genuinely follow data across function and file boundaries
from those that only pattern-match a sink — covering all twelve languages.
`tools/recall_by_shape.py` reports recall per shape — see
[SCANNER_COMPARISON](docs/SCANNER_COMPARISON.md#analysis-depth-recall-by-sample-shape), which also
publishes what this design deliberately cannot distinguish.

See [`corpus/STATUS.md`](corpus/STATUS.md) for the authoritative, dated record and
[`corpus/TAXONOMY.md`](corpus/TAXONOMY.md) for exactly which CWE Top 25 classes each language
covers.

## Quick start

```bash
pip install pytest          # only dependency; the tools themselves are stdlib-only
python -m pytest tests/ -v  # 566 tests: comparator + generator unit tests, self-consistency per
                             # language, gold-file regression pins, flow-fidelity & technique mapping tests,
                             # dashboard generator tests, stats & uncertainty tests, async depth suite contract tests,
                             # prompt-injection & adversarial suites, stored-injection & crypto/SSRF suites, IaC supply-chain,
                             # concurrency & TOCTOU suite, XXE & deserialization suite, sanitizer-bypass matrix suite,
                             # runnable app DAST tests, x86_64/ARM64/Wasm low-level assembly suites, polyglot microservice suites,
                             # and ten discipline suites: Rust's unsafe-boundary, Zig's safety-boundary,
                             # C's dangerous-function axis, Python's path-sanitized depth axis, C++'s RAII discipline,
                             # JS's prototype discipline, C#'s safe-API discipline, TypeScript's type-guard discipline,
                             # PHP's web-defense discipline, and Solidity's smart contract ReentrancyGuard discipline.
```

Repository layout at a glance: `corpus/` (samples and generated `gold.sarif.json`), `tools/` (stdlib-only CLIs),
`scripts/` (shell/Python helpers such as `remap_scanner_output.py`, `build_site.sh`), `apps/runnable_app/` (DAST target),
`mappings/` (declared scanner capabilities), `tests/` (unit, contract, dast, fixtures), and `specs/` (design record).
See [ARCHITECTURE](docs/ARCHITECTURE.md).

Then see the [User Guide](docs/user-guide/README.md) for the full walkthrough, [USING](docs/USING.md) to benchmark a scanner, or
[`specs/001-java-go-python-corpus/quickstart.md`](specs/001-java-go-python-corpus/quickstart.md)
for the full runnable validation walkthrough.

## License

[Apache License 2.0](LICENSE).
