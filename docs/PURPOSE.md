<p align="center"><img src="../assets/brand/mark-512.png" alt="Synth logo" width="96"></p>

# Purpose

## The problem

Claims about SAST (static application security testing) scanner quality — "catches 95% of SQL
injection," "low false-positive rate" — are usually unverifiable. Vendors benchmark against their
own private test suites, if they benchmark at all. There is no small, inspectable, versioned
ground truth that anyone can point an arbitrary scanner at and get a real precision/recall/F1
number back.

## What Synth is

Synth is two things that work together:

1. **A synthetic vulnerability corpus** — hand-authored, intentionally vulnerable (and safe/clean
   "negative") code samples across 15 languages (Java, Go, Python, Rust, Zig, C, C++, JavaScript, C#, TypeScript,
   PHP, Solidity, plus x86_64 / ARM64 assembly and WebAssembly), covering the CWE Top 25 Most Dangerous
   Software Weaknesses and companion threat suites (prompt injection, crypto/JWT/SSRF, IaC supply chain,
   concurrency/TOCTOU, XXE/deserialization, sanitizer bypass), each annotated with exactly where its vulnerability lives.
2. **A gold-standard evaluation harness** — a small CLI tool that compares any scanner's SARIF
   output against that ground truth and reports True Positives, False Positives, False Negatives,
   Precision, Recall, and F1.

Point any SARIF-emitting scanner at `corpus/<language>/` and get an objective, reproducible score
— no vendor cooperation required, no private test suite, nothing to trust but the corpus itself
(which is small enough to read end to end). The same ground truth also benchmarks LLM agents
(blinded export, multi-trial runs, Pass@k) with 95% confidence intervals.

## Why "synthetic"

Every sample is written specifically for this corpus — never copied or adapted from real
production code — so the corpus can be published, extended, and scanned by anyone without ever
touching a real vulnerability, a real credential, or a real exploitable system. See the
[Data & Artifact Standards](../.specify/memory/constitution.md#data--artifact-standards)
in the project constitution.

## Why this design

- **Gold Standard Supremacy**: the corpus's own ground truth is never reinterpreted per scanner —
  see [Principle I](../.specify/memory/constitution.md#i-gold-standard-supremacy).
- **Deterministic comparison**: the same inputs always produce the same score — see
  [Principle II](../.specify/memory/constitution.md#ii-deterministic-reproducible-comparison).
- **CLI-first**: every capability is a scriptable, CI/CD-ready command — see
  [Principle III](../.specify/memory/constitution.md#iii-cli-first-pipeline-native).
- **Test-first scoring logic**: the comparator's matching logic is the one piece of code where a
  silent bug would be most damaging, so it's built test-first, non-negotiably — see
  [Principle IV](../.specify/memory/constitution.md#iv-test-first-for-scoring-logic-non-negotiable).

The full governance document is the [project constitution](../.specify/memory/constitution.md).

## Roadmap

Java, Go, Python, Rust, Zig, and C were the first six languages, built and rolled out one at a time
(see the [constitution's rollout rule](../.specify/memory/constitution.md#corpus-scope--language-rollout)
and [`corpus/STATUS.md`](../corpus/STATUS.md) for what's actually complete today).

Rust, Zig, and C each reached 23 applicable classes — the most of any language — by independently
reconsidering the memory-safety classes every memory-managed language had to omit, each against its
own model rather than assuming a predecessor's answers carry over. The most interesting result of
the rollout so far came out of that discipline: **each language's cheap-heuristic false positives
live somewhere structurally different**, so each needs its own kind of "looks dangerous but is
actually sound" negative sample.

| Language | What gates danger | Cheap heuristic a scanner would use | Discipline set |
|---|---|---|---|
| Rust | the `unsafe` keyword | "flag every `unsafe` block" | 7 classes |
| Zig | the `@setRuntimeSafety` toggle | "flag every disabled-safety scope" | 5 classes |
| C | **nothing** — every access is unchecked, always | "flag every `strcpy`/`memcpy`/`system`" | **4 classes** |

C is the case that shows the concept transforming rather than transferring. It has no danger marker
at all — `buf[i] = x` looks identical whether `i` is checked or attacker-controlled — so what
survives is the *purpose*, not the mechanism: C's axis is keyed to a library-call **name**, which
makes it the most realistic of the three, since "flag every `strcpy`" is what shipping tools
(flawfinder, RATS, cppcheck) literally do. C's set is also not a subset of either predecessor's: it
adds CWE-078 (`system()` is universally banned by name) and drops CWE-476 and CWE-094 (a
possibly-NULL dereference and a function-pointer cast need no keyword, no toggle, and no flaggable
call). See [`specs/004-c-corpus/research.md`](../specs/004-c-corpus/research.md) for the full
derivation, including why CWE-119 was reconsidered on a real counter-argument and still omitted.

### Depth: telling a taint engine from a grep

Breadth across languages was only half the problem. Until recently *every* sample in the corpus was
a single self-contained function, which meant a scanner needed no dataflow analysis at all to score
perfectly — the corpus could not distinguish a serious taint engine from a well-tuned grep.

[`specs/005-interprocedural-depth/`](../specs/005-interprocedural-depth/) closes that for Python, and
[`specs/006-depth-all-languages/`](../specs/006-depth-all-languages/) completes it for the other
five, by adding samples where the untrusted source and the dangerous sink are separated by a
function boundary, or by a file boundary. The ground truth
stays a single location at the sink: a scanner that cannot follow the flow simply fails to report
the sink and takes a false negative, so the discriminating signal is the miss, not the path — and
the baseline scoring path needs no changes at all.

Two design choices keep that honest. Samples are added only to classes whose flaw is *actually a
flow* — lengthening a call chain around a missing authorization check tests nothing. And each such
class gains a negative sample where the flow genuinely crosses the boundary but a sanitizer
neutralizes it, placed in a different function from the sink, so a scanner cannot clear it by local
pattern matching.

The limit of this design is published rather than hidden: a scanner that reports every sink and
follows nothing still achieves full recall, and is separated from real flow analysis *only* by
precision. That number is in
[SCANNER_COMPARISON](./SCANNER_COMPARISON.md#analysis-depth-recall-by-sample-shape), and closing the
gap is exactly what the deferred partial-credit work below would buy.

Measured against four real scanners, the samples separate two behaviours that aggregate scores had
been blurring together. **Taint-style rules break at depth**: Semgrep's SQL-injection recall drops
from 0.667 to 0.000 the moment the string formatting moves one function away. **Name-matching tools
are depth-invariant**: gosec and flawfinder score identically at every depth on the classes they
cover, because they match the sink call itself and never look at where the argument came from — not
a corpus failure, but the corpus showing plainly that those tools do no dataflow analysis at all.

Sharpest of all are the *operator-sink* classes (out-of-bounds access, integer overflow), where the
dangerous operation is an operator rather than a library call. There is no name to match, so they are
the only classes with no fallback: flawfinder, with 118 raw findings on the C corpus, scores **zero
on every one of them at every depth**.

### Flow-fidelity: partial credit via SARIF codeFlows and MITRE ATT&CK / ATLAS

With [`specs/007-codeflows-partial-credit/`](../specs/007-codeflows-partial-credit/), Synth adds two companion capabilities:

1. **Flow-fidelity scoring (`tools/score_codeflows.py`)**: evaluates SARIF `codeFlows` / `threadFlows`
   on depth samples. It classifies each depth-eligible finding into `flow_matched` (source and sink
   both verified within line tolerance), `flow_wrong_source` (sink matched but source mismatched),
   or `no_flow_reported` (sink flagged without a reported flow). This separates true taint tracers
   from sink-only flaggers directly in recall, without changing the baseline comparator (`tools/evaluate_scanner.py`).
2. **MITRE ATT&CK & ATLAS technique mapping (`corpus/TECHNIQUE_MAPPING.md` and `tools/technique_mapping.py`)**:
   maps all 25 CWE taxonomy classes to enterprise ATT&CK (e.g., `T1190`, `T1059`) and ATLAS (e.g., `AML.T0010`)
   technique IDs, allowing scans to be aggregated by adversarial technique category (`by_technique`).

Follow-ups remaining:

- Delivered since: C++ (RAII discipline), JavaScript, C#, TypeScript, PHP, Solidity, five framework
  mirrors, async/event-loop depth suites, eight companion threat suites, low-level assembly/Wasm
  suites, and a polyglot microservice suite. Ten false-positive discipline suites now guard the
  language corpora. See [`corpus/STATUS.md`](../corpus/STATUS.md) and the [ROADMAP](./ROADMAP.md) for
  what is next.
- A next-generation scanner with real cross-module taint-tracking capability, motivated directly
  by this corpus's own benchmark results — being designed in its own repository,
  [bsommers/flowscope](https://github.com/bsommers/flowscope), kept separate from this one so
  the tool being benchmarked never shares a codebase with the benchmark it's measured against
  (see that repo's `BETTER_SCANNER.md` for the design brief).

See also: [User Guide](./user-guide/README.md) · [USING](./USING.md) · [ARCHITECTURE](./ARCHITECTURE.md) · [CORPUS](./CORPUS.md) ·
[DEVELOPMENT](./DEVELOPMENT.md)
