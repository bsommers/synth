# Development

This page is for someone working on **the tooling itself** (`tools/generate_gold.py`,
`tools/evaluate_scanner.py`) or the Spec Kit workflow this project uses. For corpus content, see
[CORPUS](./CORPUS.md).

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate   # optional but recommended
pip install pytest
```

No other dependencies — both tools are Python standard-library only, per the constitution's
[CLI-First, Pipeline-Native principle](../.specify/memory/constitution.md#iii-cli-first-pipeline-native)
and the stdlib-only preference recorded in
[plan.md](../specs/001-java-go-python-corpus/plan.md#technical-context).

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

## Running the tests

```bash
python -m pytest tests/ -v  # 566 tests (~5.4s execution)
```

- `tests/unit/` — comparator, stats engine, IRT calibrator, fix-quality scorer, binary SAST adapter, and generator logic, in isolation.
- `tests/dast/` — live E2E DAST exploitability test harness on ephemeral HTTP sockets.
- `tests/contract/test_corpus_self_consistency.py` — parametrized across all 12 core languages (`c, cpp, csharp, go, java, javascript, php, python, rust, solidity, typescript, zig`); regenerates each language's `gold.sarif.json`, checks byte-identity, and asserts perfect self-consistency.
- `tests/contract/test_*_asm_corpus.py` & `test_wasm_corpus.py` — self-consistency verification across x86_64, ARM64, and WebAssembly suites.
- `tests/contract/test_async_*_self_consistency.py` — self-consistency verification across all 4 asynchronous event-loop suites (Python, JS, Go, C#).
- `tests/contract/test_*_corpus.py` — contract and self-consistency tests across all 8 companion threat suites (`crypto-jwt-ssrf`, `concurrency-toctou`, `xxe-deserialization`, `sanitizer-bypass`, `prompt-injection`, `adversarial`, `stored-injection`, `iac-supply-chain`).
- `tests/contract/test_*_discipline.py` — 10 false-positive discipline suites (C dangerous functions, C++ RAII, C# safe APIs, JS prototypes, PHP web defense, Python path sanitization, Rust unsafe boundaries, Solidity ReentrancyGuard, TypeScript type guards, Zig safety boundaries).
- `tests/contract/test_gold_files_unchanged.py` — SHA-256 regression pins for all committed gold files.

CI runs the same command on every push — see
[`.github/workflows/ci.yml`](../.github/workflows/ci.yml).


## Test-first is not optional here

The constitution's
[Principle IV](../.specify/memory/constitution.md#iv-test-first-for-scoring-logic-non-negotiable)
is explicit: any code affecting TP/FP/FN classification or metric computation gets its tests
written first, and a reviewer confirms they fail before the implementation lands. This isn't
stylistic — a silent off-by-one in this codebase doesn't crash, it just quietly corrupts every
benchmark result downstream. If you're changing `evaluate_scanner.py`'s matching logic or
`generate_gold.py`'s marker parsing, add or update the corresponding test in `tests/unit/` first,
confirm it fails against the old code, then implement.

## Troubleshooting

**A language's contract test fails self-consistency.** Run the two commands by hand to see which
half breaks:

```bash
python tools/generate_gold.py --language <lang>          # does generation itself error?
python tools/evaluate_scanner.py --gold corpus/<lang>/gold.sarif.json \
                                  --scanner corpus/<lang>/gold.sarif.json   # or does scoring?
```

`generate_gold.py`'s errors name the exact file and rule violated (mismatched marker, missing
marker, wrong variant count, non-contiguous indices) — see
[`contracts/marker-format.md`](../specs/001-java-go-python-corpus/contracts/marker-format.md) for
the full list.

**Regenerating `gold.sarif.json` produces a diff.** This should never happen from an unchanged
source tree (Principle II — determinism). If it does after you've edited a sample, that's
expected — commit the regenerated file alongside your sample change. If it happens with *no*
sample changes, that's a determinism bug in the generator — file it as such.

## The Spec Kit workflow

This project's first real feature (the corpus + harness) was built through the Spec Kit command
sequence, and the resulting artifacts are the living design record:

```text
/speckit-constitution   → .specify/memory/constitution.md
/speckit-specify        → specs/001-java-go-python-corpus/spec.md
/speckit-plan            → plan.md, research.md, data-model.md, contracts/, quickstart.md
/speckit-tasks            → tasks.md
/speckit-analyze          → (read-only cross-artifact consistency report)
/speckit-implement        → the actual corpus/ and tools/ code
```

Follow-on work (a new language, a new harness capability) should go through the same sequence
rather than being added ad hoc — that's what keeps `specs/*/research.md` and `data-model.md`
trustworthy as *why* documentation instead of going stale.

## Governance

Any change to matching/scoring logic, the CLI surface, or SARIF handling is checked against the
[project constitution](../.specify/memory/constitution.md) — see its Governance section for
amendment and versioning rules if the constitution itself needs to change.
