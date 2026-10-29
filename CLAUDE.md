# Synth — SAST Benchmark & Synthetic Vulnerability Corpus

A synthetic vulnerability corpus and gold-standard SARIF evaluation harness for benchmarking SAST (static application security testing) scanners reproducibly against unambiguous ground truth.

## Project Quick Reference

- **Languages Supported (15)**: `java`, `go`, `python`, `rust`, `zig`, `c`, `cpp`, `javascript`, `csharp`, `typescript`, `php`, `solidity`, `x86_64-asm`, `arm64-asm`, `wasm`.
- **Companion Mirrors (5)**: `corpus/python-flask/`, `corpus/javascript-express/`, `corpus/java-spring/`, `corpus/go-gin/`, `corpus/csharp-aspnet/`.
- **Async & Event-Loop Suites (4)**: `corpus/async-python/`, `corpus/async-javascript/`, `corpus/async-go/`, `corpus/async-csharp/`.
- **Companion Threat Suites (8)**: `corpus/prompt-injection/`, `corpus/adversarial/`, `corpus/stored-injection/`, `corpus/crypto-jwt-ssrf/` ([`docs/CRYPTO_JWT_SSRF_SUITE.md`](docs/CRYPTO_JWT_SSRF_SUITE.md)), `corpus/iac-supply-chain/`, `corpus/concurrency-toctou/` ([`docs/CONCURRENCY_TOCTOU_SUITE.md`](docs/CONCURRENCY_TOCTOU_SUITE.md)), `corpus/xxe-deserialization/` ([`docs/XXE_DESERIALIZATION_SUITE.md`](docs/XXE_DESERIALIZATION_SUITE.md)), `corpus/sanitizer-bypass/` ([`docs/SANITIZER_BYPASS_SUITE.md`](docs/SANITIZER_BYPASS_SUITE.md)).
- **Low-Level Assembly Suites (3)**: `corpus/x86_64-asm/`, `corpus/arm64-asm/`, `corpus/wasm/`.
- **Polyglot Distributed Suites (1)**: `corpus/polyglot-microservices/`.
- **Sanitizers Matrix**: `corpus/sanitizers/` (24 defensive guard samples evaluating FP pruning).
- **Dashboard Generator**: `tools/generate_dashboard.py` and turnkey runner `./run_dashboard.sh`.

## Essential Commands

```bash
# Run all tests (566 tests, ~5.4s execution)
pytest tests/ -v

# Regenerate gold SARIF for a language (deterministic, stdlib only)
python tools/generate_gold.py --language <language>

# Evaluate scanner output against gold SARIF (with exact Clopper-Pearson / Wilson 95% CIs, MCC/Youden's J, and optional rule alias resolution)
python tools/evaluate_scanner.py --gold corpus/<language>/gold.sarif.json --scanner /path/to/output.sarif.json --ci --allow-aliases

# Adapt Binary SAST / Decompiler tool output (Ghidra, angr, Binary Ninja) to standard SARIF v2.1.0
python tools/adapt_binary_sast.py --input findings.json --output report.sarif.json --tool ghidra

# Export blinded corpus for unassisted LLM benchmark (blanks GOLD/SOURCE marker lines only, preserving line numbers; other comments are kept)
python tools/export_blinded.py --corpus corpus/<language> --out-dir /tmp/blinded

# Run multi-trial agent benchmark driver with canary checking
python tools/run_agent_benchmark.py --corpus corpus/<language> --gold corpus/<language>/gold.sarif.json --agent-cmd "my_agent --dir {corpus_dir} > {out_file}" --runs 3

# Adapt LLM/agent output (Markdown table, JSON, text) into standard SARIF v2.1.0
python tools/adapt_agent_output.py --input agent_output.md --output agent.sarif.json

# Score agent patch fix quality (syntax integrity, sink remediation, non-destructive editing)
python tools/score_fix_quality.py --original app.py --patched app_fixed.py --line 42 --cwe CWE-089

# Rasch Item Response Theory (1-PL IRT) difficulty calibration
python tools/irt_calibration.py --matrix matrix.json --out irt_report.json

# Score CodeFlow taint tracking fidelity
python tools/score_codeflows.py --gold corpus/<language>/gold.sarif.json --scanner /path/to/output.sarif.json

# Evaluate recall across sample shapes (single-function, interprocedural, cross-file)
python tools/recall_by_shape.py --gold corpus/<language>/gold.sarif.json --scanner /path/to/output.sarif.json

# Validate MITRE ATT&CK and ATLAS technique mappings
python tools/technique_mapping.py --validate

# Generate HTML benchmark dashboard
./run_dashboard.sh corpus          # Full multi-language corpus summary
./run_dashboard.sh python          # Python multi-scanner comparison
# Generate badges (SVG, Shields.io JSON, Markdown)
python tools/generate_badges.py --corpus-dir corpus --scanners-dir .scanners/out --output-dir site/badges

# Package full static site bundle for GitHub Pages
./scripts/build_site.sh --output-dir site
```

## Architectural Contracts & Invariants

1. **Zero External Dependencies for Tooling**: All tools under `tools/` must be pure Python standard library. `pytest` is the only external dependency, used solely for testing.
2. **Gold Standard Generation**: Never hand-edit `corpus/<lang>/gold.sarif.json`. It is generated deterministically by `tools/generate_gold.py`.
3. **Marker Convention**:
   - Sink marker: `// GOLD: CWE-XXX` or `# GOLD: CWE-XXX` on the line immediately preceding the vulnerable sink.
   - Source marker (depth samples): `// GOLD_SOURCE: CWE-XXX` or `# GOLD_SOURCE: CWE-XXX` on the line immediately preceding untrusted input source.
   - Negative samples: Must **never** contain `GOLD:` markers.
4. **Depth Sink Discipline**: Sinks in depth samples (`vuln_interproc_1.*`, `vuln_crossfile_1/*`) must never perform string concatenation or composition on the marked sink line itself. Composition belongs in caller/handler functions so the sink receives an opaque parameter.
5. **Synthetic & Safe**: No real API keys, credentials, or live targets. Use placeholder names (`hunter2_placeholder_password`) and RFC 2606 domain names (`example.com`).
6. **False-Positive Discipline Suites (10)**:
   - Rust: Unsafe boundary discipline (`tests/contract/test_rust_unsafe_boundary_discipline.py`)
   - Zig: Safety boundary discipline (`tests/contract/test_zig_safety_boundary_discipline.py`)
   - C: Dangerous-function discipline (`tests/contract/test_c_dangerous_function_discipline.py`)
   - C++: RAII discipline (`tests/contract/test_cpp_raii_discipline.py`)
   - JavaScript: Prototype mutation discipline (`tests/contract/test_js_prototype_discipline.py`)
   - Python: Path sanitized depth discipline (`tests/contract/test_python_path_sanitized_discipline.py`)
   - C#: Safe API / Parameterization discipline (`tests/contract/test_csharp_discipline.py`)
   - TypeScript: Type-guard & branded validation discipline (`tests/contract/test_ts_type_guard_discipline.py`)
   - PHP: Web defense & parameterization discipline (`tests/contract/test_php_discipline.py`)
   - Solidity: ReentrancyGuard & SafeERC20 discipline (`tests/contract/test_solidity_discipline.py`)
7. **Documentation Coherence Invariant**: Whenever a new feature, corpus, language, or depth suite is added or modified, documentation (`README.md`, `docs/*`, `corpus/STATUS.md`, `CLAUDE.md`, `CHANGELOG.md`, `QUICKSTART_CHEATSHEET.md`) must be refreshed to reflect accurate counts, commands, test totals, and cross-references.

## Subagent Model Selection & Efficiency Guidelines

- **Cheaper Models Preference**: Use cheaper / faster models (such as `flash`, `flash_lite`, Haiku) wherever possible for subagents performing mechanical, templated, repetitive, file-reading, or well-specified tasks that do not require deep architectural planning.
- **Model Escalation**: Reserve high-tier models (`pro`, Sonnet, Opus) strictly for complex architectural design, ambiguous refactoring, or high-risk multi-step reasoning.

## Git Remotes & Daily Workflow

- **Upstream Authoritative**: `https://github.com/bsommers/synth.git` (`upstream`)
- **Organization Origin**: `https://github.com/nonontic/synth.git` (`origin`)

### Daily Workflow

Once configured, your workflow on this machine is simple:

- **Pull authoritative updates from bsommers**:
  ```bash
  git pull upstream master
  ```
- **Push updates to nonontic**:
  ```bash
  git push origin master
  ```

## Current Status & Next Steps

- **Completed**: Features 001 through 022 (12 core languages + 5 framework mirrors + 4 async depth suites + sanitizers matrix + HTML dashboard generator + automated CI benchmark matrix & badges + AI agent evaluation tooling + 8 companion threat suites including Phase 2 Tier 2 modern weaknesses expansion and the Phase 3.2 sanitizer-bypass matrix).


