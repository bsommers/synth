# Synth — SAST Benchmark & Synthetic Vulnerability Corpus

A synthetic vulnerability corpus and gold-standard SARIF evaluation harness for benchmarking SAST (static application security testing) scanners reproducibly against unambiguous ground truth.

## Project Quick Reference

- **Languages Supported (9)**: `java`, `go`, `python`, `rust`, `zig`, `c`, `cpp`, `javascript`, `csharp`.
- **Companion Mirrors (5)**: `corpus/python-flask/`, `corpus/javascript-express/`, `corpus/java-spring/`, `corpus/go-gin/`, `corpus/csharp-aspnet/`.
- **Sanitizers Matrix**: `corpus/sanitizers/` (24 defensive guard samples evaluating FP pruning).
- **Dashboard Generator**: `tools/generate_dashboard.py` and turnkey runner `./run_dashboard.sh`.

## Essential Commands

```bash
# Run all tests (301 tests, ~1s execution)
pytest tests/ -v

# Regenerate gold SARIF for a language (deterministic, stdlib only)
python tools/generate_gold.py --language <language>

# Evaluate scanner output against gold SARIF
python tools/evaluate_scanner.py --gold corpus/<language>/gold.sarif.json --scanner /path/to/output.sarif.json

# Score CodeFlow taint tracking fidelity
python tools/score_codeflows.py --gold corpus/<language>/gold.sarif.json --scanner /path/to/output.sarif.json

# Evaluate recall across sample shapes (single-function, interprocedural, cross-file)
python tools/recall_by_shape.py --gold corpus/<language>/gold.sarif.json --scanner /path/to/output.sarif.json

# Validate MITRE ATT&CK and ATLAS technique mappings
python tools/technique_mapping.py --validate

# Generate HTML benchmark dashboard
./run_dashboard.sh corpus          # Full 9-language corpus summary
./run_dashboard.sh python          # Python multi-scanner comparison
./run_dashboard.sh all             # All dashboards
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
6. **False-Positive Discipline Suites**:
   - Rust: Unsafe boundary discipline (`tests/contract/test_rust_unsafe_boundary_discipline.py`)
   - Zig: Safety boundary discipline (`tests/contract/test_zig_safety_boundary_discipline.py`)
   - C: Dangerous-function discipline (`tests/contract/test_c_dangerous_function_discipline.py`)
   - C++: RAII discipline (`tests/contract/test_cpp_raii_discipline.py`)
   - JavaScript: Prototype mutation discipline (`tests/contract/test_js_prototype_discipline.py`)
   - Python: Path sanitized depth discipline (`tests/contract/test_python_path_sanitized_discipline.py`)
   - C#: Safe API / Parameterization discipline (`tests/contract/test_csharp_discipline.py`)

## Current Status & Next Steps

- **Completed**: Features 001 through 014 (all 9 core languages + 5 framework mirrors + sanitizers matrix + HTML dashboard generator).
- **Next Roadmap Item**: Feature 015: Automated CI Benchmark Matrix & Badges (`docs/ROADMAP.md`).
- **Active Handoff**: See `.continue-here.md` for session resume context.
