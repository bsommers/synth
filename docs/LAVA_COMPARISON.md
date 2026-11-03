# Synth vs LAVA — Comparative Review

**Date:** 2026-10-30
**Subject:** [panda-re/lava](https://github.com/panda-re/lava) (MIT Lincoln Laboratory / NYU / Northeastern), shallow clone at `0363b77` (2026-10-25).
**Method:** Read-only review of the README, `docs/`, directory layout and `LICENSE`. Nothing from LAVA was executed.

**Provenance caveat:** Rows marked ⚠ come from background knowledge of the LAVA paper, not from the cloned repository. Verify them against the paper before citing.

## Summary

The two projects overlap on "ground truth for tool evaluation" and little else. LAVA *injects* bugs into real C programs and proves each with a triggering input, aimed at dynamic bug finders. Synth ships *curated synthetic samples* with in-source markers and derives deterministic SARIF gold, aimed at static scanners.

## Comparison

| Dimension | **Synth** | **LAVA** |
|---|---|---|
| **Core idea** | Hand-authored synthetic samples with in-source `GOLD:` markers. Ground truth is *declared*; gold is generated from it. | Automatically *injects* bugs into real programs. Ground truth is a triggering input per bug. |
| **Primary target** | Static analysis (SAST), scored on findings and locations. | Dynamic bug finders such as fuzzers and symbolic execution (README: "bug-finding tools"). ⚠ The paper also evaluates static tools. |
| **Truth artifact** | SARIF 2.1.0 `gold.sarif.json`, byte-deterministic, hash-pinned in tests. | Triggering inputs plus a PostgreSQL bug database. No SARIF in the repo. |
| **Languages** | 15 (12 source languages plus x86_64, arm64, wasm). | C only (how-to prerequisite: "Target is written in c"). |
| **Subject programs** | Synthetic snippets, interprocedural and cross-file depth samples, framework mirrors, async suites. | Real C programs: base64, md5sum, uniq, who, libpng, libxml2, openssl, sqlite, freetype2, lcms2, others. |
| **Realism** | Low to medium; small and clean by design. | High; bugs sit deep in real code and are triggered by real inputs. |
| **Vulnerability range** | 36 CWE classes (crypto/JWT/SSRF, TOCTOU, XXE, deserialization, prompt injection, IaC, sanitizer bypass, and more). | Narrow synthetic class (⚠ taint-driven buffer overflows). Low class diversity. |
| **Negatives / false positives** | First-class: mandatory negatives, safe-API and sanitizer matrices, 10 FP-discipline suites. | Not a design goal. ⚠ Normal inputs rarely trigger a bug, so it measures bugs *found*, not false alarms. |
| **Taint-flow scoring** | Scores SARIF `codeFlows`, recall by sample shape, depth-sink discipline. | Taint is the *injection mechanism* (PANDA dynamic taint), not a scored dimension. |
| **Statistics** | Clopper-Pearson and Wilson 95% CIs, MCC, Youden's J, Rasch IRT difficulty, alias resolution. | None in the repo. |
| **Scale** | Fixed, curated; 566 contract tests. | Large, on demand; Rode0day competition tooling in `docs/RODE0DAY.md`. |
| **Reproducibility** | Deterministic generation; gold never hand-edited. | Depends on the PANDA record/replay environment, DB state and build. |
| **LLM / agent evaluation** | Blinded export, multi-trial runner, canary check, patch-fix scoring, latency/token/cost telemetry. | None. |
| **Setup cost** | Python stdlib plus `pytest`; tests run in about 5 s. | Heavy: Docker or Ubuntu 22.04, PANDA, PostgreSQL, 32-bit builds. |
| **License** | Apache-2.0 (`LICENSE`, `pyproject.toml`). | GPL-2.0. |

## Assessment

**Synth is ahead on:** static-scanner scoring, language and vulnerability-class breadth, false-positive measurement, statistical rigor, agent/LLM benchmarking, and zero-infrastructure reproducibility.

**LAVA is ahead on:** real-world realism, bugs proven by a triggering input, scale, and standing in the fuzzing community. Synth has no equivalent of a bug demonstrated reachable by an actual input.

**Synth's main weakness:** A scanner can score well by pattern-matching small, clean snippets that do not resemble production code. LAVA's real programs avoid that, although its bugs are artificial in a different way.

## Ideas for Synth

1. **Realism track:** Embed a few Synth bug patterns into real open-source C and Go programs, using the existing marker convention to derive gold.
2. **Verification:** Add a runnable proof-of-concept input for a subset of samples, so a bug is shown reachable and not just labeled.
3. **Licensing:** Synth is Apache-2.0 and LAVA is GPL-2.0. Apache-2.0 code cannot be combined into a GPL-2.0 work, and GPL-2.0 code copied into Synth would force Synth's combined result under GPL terms. Do not borrow LAVA code or its bundled target sources without a licensing review; using LAVA only as an external tool to generate data is a different question.

## Corrections

- 2026-10-30: An earlier version of this file listed Synth's license as "not stated". Synth is Apache-2.0.
