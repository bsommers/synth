<p align="center"><img src="../../assets/brand/mark-512.png" alt="Synth logo" width="96"></p>

# Synth User Guide

Synth is a synthetic vulnerability corpus plus a gold-standard SARIF evaluation harness. It lets you
benchmark SAST scanners, LLM agents, and binary-analysis tools reproducibly against unambiguous
ground truth. All tooling under `tools/` is pure Python standard library; `pytest` is the only
external dependency and is used only for tests.

## Pick your task

| I want to... | Read |
|---|---|
| Install, run the tests, and score my first SARIF file | [Getting started](getting-started.md) |
| Score a scanner (CIs, aliases, recall by shape, CodeFlows) | [Evaluating a scanner](evaluating-a-scanner.md) |
| Benchmark an LLM or agent, with multi-trial stats and cost | [Agent benchmarking](agent-benchmarking.md) |
| Add or change corpus samples and regenerate gold | [Adding corpus samples](adding-corpus-samples.md) |
| Produce HTML dashboards, badges, or the static site | [Dashboards and badges](dashboards-and-badges.md) |
| Fix an error message | [Troubleshooting](troubleshooting.md) |

## What is in the corpus

- **15 languages**: `java`, `go`, `python`, `rust`, `zig`, `c`, `cpp`, `javascript`, `csharp`,
  `typescript`, `php`, `solidity`, `x86_64-asm`, `arm64-asm`, `wasm`.
- **5 framework mirrors**: `python-flask`, `javascript-express`, `java-spring`, `go-gin`,
  `csharp-aspnet`.
- **4 async suites**: `async-python`, `async-javascript`, `async-go`, `async-csharp`.
- **8 companion threat suites**: `prompt-injection`, `adversarial`, `stored-injection`,
  `crypto-jwt-ssrf` (19 gold findings), `iac-supply-chain`, `concurrency-toctou` (10 gold findings),
  `xxe-deserialization` (11 gold findings), `sanitizer-bypass` (15 gold findings).
- **Other**: `polyglot-microservices`, and `sanitizers` (24 defensive-guard samples that measure
  false-positive pruning).

Every language directory has a generated `gold.sarif.json`. Per-suite detail lives in
[`corpus/README.md`](../../corpus/README.md), [`corpus/STATUS.md`](../../corpus/STATUS.md), and the
suite docs ([crypto-jwt-ssrf](../CRYPTO_JWT_SSRF_SUITE.md),
[concurrency-toctou](../CONCURRENCY_TOCTOU_SUITE.md),
[xxe-deserialization](../XXE_DESERIALIZATION_SUITE.md),
[sanitizer-bypass](../SANITIZER_BYPASS_SUITE.md)).

## Ground rules

1. Tools are stdlib-only. Do not add third-party imports to anything under `tools/`.
2. Never hand-edit `corpus/<language>/gold.sarif.json`. Edit the in-source markers and run
   `python3 tools/generate_gold.py --language <language>`.
3. Samples are synthetic and safe: placeholder credentials, RFC 2606 domains such as `example.com`.
4. The test suite (566 tests, a few seconds) is the safety net. Run `python3 -m pytest tests/` before
   and after any corpus or tool change.

## Reference docs outside this guide

[`../USING.md`](../USING.md), [`../CORPUS.md`](../CORPUS.md), [`../DEVELOPMENT.md`](../DEVELOPMENT.md),
[`../ARCHITECTURE.md`](../ARCHITECTURE.md), [`../QUICKSTART_CHEATSHEET.md`](../QUICKSTART_CHEATSHEET.md),
[`../SCANNER_COMPARISON.md`](../SCANNER_COMPARISON.md), [`../GLOSSARY.md`](../GLOSSARY.md).
