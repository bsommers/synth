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
   "negative") code samples in Java, Go, and Python, covering the CWE Top 25 Most Dangerous
   Software Weaknesses, each annotated with exactly where its vulnerability lives.
2. **A gold-standard evaluation harness** — a small CLI tool that compares any scanner's SARIF
   output against that ground truth and reports True Positives, False Positives, False Negatives,
   Precision, Recall, and F1.

Point any SARIF-emitting scanner at `corpus/<language>/` and get an objective, reproducible score
— no vendor cooperation required, no private test suite, nothing to trust but the corpus itself
(which is small enough to read end to end).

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

Java, Go, Python, Rust, Zig, and C are the first six languages, built and rolled out one at a time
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

Two further follow-ups remain explicitly deferred, not forgotten:

- Mapping the corpus's CWE classes onto MITRE ATT&CK and MITRE ATLAS technique IDs, and extending
  the harness to score inter-procedural taint-flow partial credit (see
  [research.md #5](../specs/001-java-go-python-corpus/research.md) for what's in vs. out of scope
  today) — newly more motivated now that flowscope has real cross-file taint tracking capable of
  producing the multi-hop `codeFlows` this scoring extension would need to evaluate.
- Additional languages beyond C, added one at a time following the same rollout discipline — C++
  is the natural next candidate, and the interesting question there is whether RAII and smart
  pointers reintroduce a *partial* safe subset, giving it a fourth distinct discipline axis rather
  than simply inheriting C's.
- A next-generation scanner with real cross-module taint-tracking capability, motivated directly
  by this corpus's own benchmark results — being designed in its own repository,
  [bsommers/flowscope](https://github.com/bsommers/flowscope), kept separate from this one so
  the tool being benchmarked never shares a codebase with the benchmark it's measured against
  (see that repo's `BETTER_SCANNER.md` for the design brief).

See also: [USING](./USING.md) · [ARCHITECTURE](./ARCHITECTURE.md) · [CORPUS](./CORPUS.md) ·
[DEVELOPMENT](./DEVELOPMENT.md)
