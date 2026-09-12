# Real-Scanner Comparison (Case Study)

This is a worked example of [USING](./USING.md) with real, off-the-shelf scanners, run once to
validate that the harness genuinely works against tools it has never seen — not just its own
fixtures. See [GLOSSARY](./GLOSSARY.md) for any unfamiliar terms.

## Setup

Scanners are installed fresh (none are a dependency of this project). To reproduce everything in
this document:

```bash
./scripts/setup_scanners.sh   # installs pinned versions into .scanners/ (gitignored)
./scripts/run_scanners.sh     # runs every scanner/language pair and prints these tables
```

| Scanner | Version | Language(s) | Native SARIF? |
|---|---|---|---|
| [Semgrep](https://semgrep.dev/) (`p/security-audit` ruleset) | 1.176.0 | Java, Go, Python | Yes |
| [Semgrep](https://semgrep.dev/) (`p/csharp` ruleset) | 1.176.1 | C# | Yes — `p/security-audit` as cached here carries no C#-specific rules at all (verified: 0 findings, only the pack's `<multilang>`/`json` rules matched); `p/csharp` brings 27 real C# rules |
| [Bandit](https://bandit.readthedocs.io/) | 1.9.4 | Python | No — this version's `-f` flag has no `sarif` choice; converted from its native JSON using `issue_cwe.id` |
| [gosec](https://github.com/securego/gosec) | latest | Go | Yes |
| [flawfinder](https://dwheeler.com/flawfinder/) | 2.0.20 | C | Yes (`--sarif`) |
| [CodeQL](https://codeql.github.com/) (`*-security-and-quality.qls`) | 2.26.4 | C, C++, Java, Python, C# | Yes |

## Required step: explicit rule-ID → CWE remapping

None of these scanners use our gold files' `CWE-###` convention as their SARIF `ruleId` — Semgrep
uses names like `python.lang.security.audit.eval-detected.eval-detected`, gosec uses `G204`,
Bandit uses `B603`, flawfinder uses `FF1013`. Per
[Principle V](../.specify/memory/constitution.md#v-standards-compliant-explicit-extension) ("any
taxonomy normalization must be explicit, never hardcoded into the matching loop") and
[USING.md's Rule ID alignment note](./USING.md#rule-id-alignment), `evaluate_scanner.py` does
**not** do this remapping for you. Each of these scanners happens to publish CWE metadata
alongside its own rule ID (Semgrep: a `CWE-NNN` tag; gosec: a SARIF rule
`relationships[].target` pointing at the CWE taxonomy, as does flawfinder; Bandit: a native
`issue_cwe.id` field), so
`scripts/remap_scanner_output.py` rewrites each result's `ruleId` to the matching `CWE-NNN` before
scoring. It is a script rather than part of `tools/` on purpose: the harness scores whatever it is
handed, and the mapping stays explicit, per-scanner and editable.

An earlier version of this document said no such script would ship, on the grounds that the mapping
depends on how each specific scanner exposes CWE metadata. That was right about the dependency and
wrong about the conclusion — four scanners have now been measured, each needing its own rule, and
leaving those rules unwritten meant re-deriving them from scratch every time. The script covers
exactly these four and says so.

## A real, unrelated finding: gosec requires one package per directory

The first `gosec` run against `corpus/go/` returned **zero** results — not because the corpus is
clean, but because `gosec` (like `go build`) requires every `.go` file in a directory to belong
to the same package, and this corpus deliberately gives each sample file its **own** package name
(see [ARCHITECTURE.md](./ARCHITECTURE.md)) to avoid function/type name collisions between
variants. Scanning worked once each file was copied into its own subdirectory for the run. This
is a real, load-bearing limitation of one specific tool's directory model — worth knowing before
you point your own `gosec` install at this repo directly.

## Another: CodeQL's C# extraction needs a real build to find anything security-relevant

`codeql database create --language=csharp --build-mode=none` against `corpus/csharp/`'s standalone
`.cs` files (no `.csproj`, no NuGet feed reachable from this machine) succeeds and extracts all 104
files — CodeQL bundles its own portable .NET SDK, so this works even with no system `dotnet`
installed. But `csharp-security-and-quality.qls` then returns exactly 16 results, and **every one of
them** is a build-independent code-quality rule (`cs/path-combine`, `cs/static-field-written-by-
instance`, `cs/dereferenced-value-is-always-null`, `cs/call-to-obsolete-method`) — none of its actual
taint-tracking security queries (SQL injection, XSS, command injection, …) produced a single result.
Those queries need real type resolution, which `build-mode=none` cannot give them without dependency
assemblies. This is a limitation of running CodeQL without a build, not a corpus defect — the
resulting near-zero recall (below) should be read as "CodeQL wasn't really able to run its security
analysis here" rather than "CodeQL found few C# bugs."

## Results

**Original run** (before depth samples existed; ground truth 37 Python / 43 Go / 43 Java):

| Scanner | Language | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Semgrep | Python | 3 | 5 | 34 | 0.375 | 0.081 | 0.133 |
| Bandit | Python | 7 | 15 | 30 | 0.318 | 0.189 | 0.237 |
| Semgrep | Go | 2 | 0 | 41 | 1.000 | 0.047 | 0.089 |
| gosec | Go | 5 | 12 | 38 | 0.294 | 0.116 | 0.167 |
| Semgrep | Java | 6 | 1 | 37 | 0.857 | 0.140 | 0.240 |

**Current run** (with depth samples; ground truth 50 Python / 57 Go / 57 Java / 65 C):

| Scanner | Language | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Semgrep | Python | 4 | 1 | 46 | 0.800 | 0.080 | 0.146 |
| Bandit | Python | 10 | 23 | 40 | 0.303 | 0.200 | 0.241 |
| Semgrep | Go | 2 | 0 | 55 | 1.000 | 0.035 | 0.068 |
| gosec | Go | 9 | 11 | 48 | 0.450 | 0.158 | 0.234 |
| Semgrep | Java | 8 | 2 | 49 | 0.800 | 0.140 | 0.239 |
| flawfinder | C | 5 | 21 | 60 | 0.192 | 0.077 | 0.110 |

**C# run** (ground truth 57 — Feature 013):

| Scanner | Language | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Semgrep (`p/csharp`) | C# | 9 | 4 | 48 | 0.692 | 0.158 | 0.257 |
| CodeQL (`csharp-security-and-quality.qls`, `build-mode=none`) | C# | 1 | 0 | 56 | 1.000 | 0.018 | 0.035 |

CodeQL's precision-1.000-recall-0.018 line is the tell for the extraction limitation described
above: its lone true positive is one of the 16 code-quality-only findings that happened to land on
a real gold sink, not a security query catching a real flow.

Aggregate recall falls for most tools simply because the ground truth grew by samples they cannot
reach. The per-shape breakdown below is what actually says why.

**Methodology, applied uniformly:** a result is dropped if its rule maps to no CWE this corpus
covers, so a scanner is not charged a false positive for correctly finding a class the ground truth
does not contain. An earlier version of the two Python rows was computed *without* that filter,
inflating their false positives (Semgrep 10 rather than 1, Bandit 26 rather than 23) and
understating precision. True positives, false negatives and recall are unaffected — filtering can
only remove results that never matched gold — so every per-shape figure below stands unchanged.
`scripts/run_scanners.sh` now runs all six pairs through one code path, which is how the
inconsistency surfaced.

(See [`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md) for what each language covers. The two tables are
not directly comparable: the ground truth grew when depth samples landed in
[`005`](../specs/005-interprocedural-depth/) and [`006`](../specs/006-depth-all-languages/).)

## Analysis depth: recall by sample shape

The Python corpus now contains three sample shapes: `single_function` (source and sink in one
function — every sample before feature `005`), `interprocedural` (separated by a function boundary),
and `cross_file` (separated by a file boundary). `tools/recall_by_shape.py` reports recall for each.

**Read this per shape, not in aggregate.** A scanner's aggregate recall is dominated by which
vulnerability *classes* it covers at all — Semgrep's 0.081 above is mostly a coverage story. Holding
the class set fixed and varying only the depth shape isolates one property: whether the scanner
follows data across boundaries.

### Real scanners

Measured with Semgrep 1.176.1 (`p/security-audit`) and Bandit 1.9.4, restricted to each language's
**flow-bearing classes** — the ones that carry all three shapes. Restricting matters: the
`single_function` partition spans every class in the language, so comparing it to the depth
partitions unrestricted would measure class coverage rather than analysis depth.

| Scanner | Language | single_function | interprocedural | cross_file |
|---|---|---|---|---|
| Semgrep 1.176.1 | Python | 3/21 = 0.143 | 1/9 = 0.111 | **0/4 = 0.000** |
| Bandit 1.9.4 | Python | 7/21 = 0.333 | 2/9 = 0.222 | 1/4 = 0.250 |
| Semgrep 1.176.1 | Go | 2/23 = 0.087 | 0/10 = 0.000 | 0/4 = 0.000 |
| Semgrep 1.176.1 | Java | 4/23 = 0.174 | 2/10 = 0.200 | 0/4 = 0.000 |
| gosec 2.x | Go | 3/23 = 0.130 | 2/10 = 0.200 | 2/4 = 0.500 |
| flawfinder 2.0.20 | C | 3/27 = 0.111 | 1/12 = 0.083 | 1/4 = 0.250 |

Those aggregates are still confounded, though — `single_function` carries 2-3 variants per class
using different idioms, so a scanner with no rule for one idiom looks worse there for reasons
unrelated to depth. The comparison below holds the class set fixed *and* restricts to the classes
each tool demonstrably has a rule for (it found at least one single-function sample of that class).
That is the sharpest form of the measurement, and it changes the conclusion:

| Scanner | Language | Classes it detects at all | single_function | interprocedural | cross_file |
|---|---|---|---|---|---|
| gosec 2.x | Go | CWE-022, 078, 276 | 5/7 = 0.714 | **2/2 = 1.000** | **2/2 = 1.000** |
| Bandit 1.9.4 | Python | CWE-078, 089, 502 | 7/8 = 0.875 | 2/3 = 0.667 | 1/2 = 0.500 |
| Semgrep 1.176.1 | Python | CWE-078, 502 | 3/5 = 0.600 | 1/2 = 0.500 | **0/1 = 0.000** |
| flawfinder 2.0.20 | C | CWE-078 | 3/3 = 1.000 | **1/1 = 1.000** | **1/1 = 1.000** |
| Semgrep 1.176.1 | Java | CWE-089, 094, 276, 502 | 6/9 = 0.667 | 2/3 = 0.667 | **0/1 = 0.000** |
| Semgrep 1.176.1 | Go | CWE-089 | 2/3 = 0.667 | **0/1 = 0.000** | **0/1 = 0.000** |
| Semgrep (`p/csharp`) | C# | CWE-022, 089, 502 | 6/7 = 0.857 | 2/3 = 0.667 | 1/2 = 0.500 |

**There are two distinct behaviours here, and separating them is what the depth samples are for.**

*Name-matching tools are depth-invariant.* gosec and flawfinder score the **same at every depth** on
the classes they cover, because their rules match the sink call itself — `exec.Command`, `system`,
`os.ReadFile`, `chmod` — and never look at where the argument came from. Moving the source a function
or a file away changes nothing for them. That is not a corpus failure; it is the corpus showing
plainly that these tools perform no dataflow analysis at all.

*Taint-style rules break at depth.* Semgrep's SQL-injection rule wants to see a formatted string
reaching a query call. Move the formatting one function away and it drops from 0.667 to 0.000 (Go);
move it one file away and Java's drops to 0.000 too. Same tool, same classes, only the distance
changed.

> **Correction.** An earlier version of this section claimed cross-file recall was "0.000 for every
> scanner in every language measured." That held for the two Semgrep runs available at the time, but
> gosec and flawfinder refute it: both score 1.000 on cross-file for their detectable classes. The
> accurate statement is the one above — depth defeats *taint-style* rules and leaves *name-matching*
> rules untouched.

Java's inter-procedural figure sitting slightly *above* its single-function one is worth explaining
rather than smoothing over. Semgrep found exactly two Java depth samples — CWE-094
(`ScriptEngine.eval`) and CWE-502 (`ObjectInputStream.readObject`) — both **banned-by-name sinks**
that it flags unconditionally, regardless of where the argument came from. No amount of distance
between source and sink hides a sink a scanner matches by name.

`specs/006-depth-all-languages/research.md` §6 predicted this effect in advance but named the wrong
class: it expected CWE-078 to be the one that stayed detectable. In practice Semgrep missed CWE-078
in both languages and caught CWE-094 and CWE-502 instead. The mechanism was predicted correctly; the
specific classes were not.

The same run also shows the corpus penalising that behaviour. Semgrep takes **2 false positives on
Java**, one of them on `cwe-502-.../negative_interproc_1.java` — a path-sanitized negative whose HMAC
verification sits in a different function from the sink. Semgrep flags `readObject` without seeing
the guard, which is exactly what the non-local sanitizer rule exists to catch.

Bandit is the one tool that scores non-zero on cross-file (1/2), which is worth not over-reading:
its hits are name-matched sinks (`os.system`, `pickle.loads`), the same depth-invariant behaviour
gosec and flawfinder show, not evidence of cross-file analysis.

**Rust and Zig have no scanner benchmarked in this repository**, so no per-shape figures are recorded
for them. Their samples are validated structurally by the test suite, and the numbers are outstanding
work rather than implied.

### The sharpest samples: operator sinks

CWE-787, CWE-125 (Rust, Zig, C) and CWE-190 (all but Python) put the dangerous operation in a
language *operator* rather than a library call — an unchecked indexed access, or an overflowing
multiplication. There is no name to match: `readings[index] = value` is textually identical to every
safe array write in the program. Every other class offers a name-based fallback, which is exactly why
gosec and flawfinder stay depth-invariant above, and why Semgrep still finds `eval` and `readObject`
at depth. These classes offer none.

`specs/006-depth-all-languages/research.md` §6 predicted that they would therefore score **zero for
any name-based scanner at any depth**. flawfinder — a purely name-based tool with a 118-finding raw
output on this corpus — confirms it exactly:

| Class | single_function | interprocedural | cross_file |
|---|---|---|---|
| CWE-787 | 0/2 | 0/1 | 0/1 |
| CWE-125 | 0/2 | 0/1 | — |
| CWE-190 | 0/2 | 0/1 | — |

Zero everywhere, including at single-function depth. An operator sink is invisible to name-based
scanning *regardless of distance*, which makes these the only classes in the corpus with no fallback
path to a passing score.

### Methodology note: gosec needs the files re-laid-out

Running `gosec ./corpus/go/...` in place finds only **3** results, all inside `vuln_crossfile_*/`
directories. That is not a finding about gosec's cross-file ability — those groups are simply the
only directories in `corpus/go/` whose files share one package, which is what `go build` and gosec
require (see the section above). Every single-file class directory is unparseable to it.

The figures in this document therefore use the documented workaround: each Go sample is copied into
its own subdirectory before scanning, and result paths are mapped back to the corpus afterwards. Any
`gosec` run against this repository in place will silently under-report for the same reason.

Recall falls as the source moves further from the sink, for both tools. Neither does interprocedural
taint tracking, so this is the expected shape of the result — and it is the first time this corpus
could show it at all.

Bandit's single cross-file hit is **CWE-078**, whose sink is `os.system`. Bandit's B605 flags that by
name regardless of its argument, so no flow analysis is required — the same banned-by-name property
recorded for C's CWE-078 in [`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md). Excluding it, Bandit's
cross-file recall is 0/3. Some classes are simply not depth discriminators for name-based tools.

One result worth calling out: on the CWE-089 cross-file sample, Bandit flags `handler.py` — where the
query string is built — while the gold finding is at the `cursor.execute()` in `database.py`. It
therefore takes **a false positive and a false negative** on the same sample. That is the corpus
working correctly: spotting a suspicious-looking string is not the same as knowing it reaches a sink.

### Scanner archetypes (modelled fixtures)

The fixtures in `tests/fixtures/` model four archetypes and are asserted by the test suite:

| Scanner archetype | single_function | interprocedural | cross_file | Precision | Recall |
|---|---|---|---|---|---|
| Sinks within one function only | 1.00 | **0.00** | **0.00** | 1.000 | 0.740 |
| Single-file analysis | 1.00 | 1.00 | **0.00** | 1.000 | 0.920 |
| Follows flows, ignores sanitizers | 1.00 | 1.00 | 1.00 | 0.847 | 1.000 |
| **Reports every sink, follows nothing** | 1.00 | 1.00 | 1.00 | **0.735** | **1.000** |

Before these samples existed, all four archetypes scored identically on Python, because every sample
was a single self-contained function. The corpus could not tell a taint engine from a grep.

> **A defect these measurements caught.** The first cut of the cross-file samples composed the
> dangerous value *inside* the sink module — `cursor.execute(f"... {user_id}")` — which made the sink
> file self-sufficient to flag. Bandit scored **0.500** on cross-file against 0.189 on
> single-function: the samples meant to be hardest were the easiest, and the cross-file structure was
> decorative. The fixtures had not caught it because they assumed the very behaviour they were meant
> to measure. Five samples were re-authored so the sink receives an already-tainted opaque value and
> the composition happens on the source side; a contract test now asserts that property structurally
> so it cannot regress.

### What this corpus cannot distinguish

The last row is published deliberately. A gold finding for a depth sample is recorded as a **single
location at the sink**, with no taint path in the ground truth — so a scanner that reports every sink
and follows nothing at all still achieves **full recall**, including on cross-file samples it did no
work to reach. It is separated from genuine flow analysis *only* by precision, through the false
positives it takes on samples where a sanitizer neutralizes the flow before the sink.

That is the honest limit of the current design, and it is asserted as a test
(`tests/contract/test_python_path_sanitized_discipline.py`) so it cannot quietly stop being true.
Closing it is exactly what the deferred `codeFlows` partial-credit work would buy: crediting a
scanner for reconstructing the path rather than only for landing on its endpoint, which would let
recall separate these archetypes too.

```bash
python tools/recall_by_shape.py \
  --gold corpus/python/gold.sarif.json \
  --scanner /path/to/your_scanner_output.sarif.json
```

## How to read this table

| Column | Meaning |
|---|---|
| **TP** (True Positive) | A real vulnerability in the corpus that the scanner correctly flagged |
| **FP** (False Positive) | Something the scanner flagged that wasn't actually a vulnerability there |
| **FN** (False Negative) | A real vulnerability the scanner missed entirely |
| **Precision** | `TP / (TP + FP)` — of everything the scanner *said* was a problem, what fraction actually was |
| **Recall** | `TP / (TP + FN)` — of everything that *is* a problem, what fraction the scanner caught |
| **F1** | The harmonic mean of Precision and Recall — one number balancing both |

Every row is a scanner run against a known-correct answer key (the gold file), so unlike a
real-world scan, we know for certain how many bugs actually exist and where — that certainty is
the entire point of a synthetic corpus.

### Row by row

- **Semgrep on Go — Precision 1.000, Recall 0.047.** It found only 2 things, but both were real
  (perfect precision) — it just barely scratched the surface (43 real issues, it caught 2). This
  is a scanner being extremely cautious: it would rather stay silent than guess wrong.
- **Bandit on Python — Precision 0.318, Recall 0.189.** It flagged 22 things, only 7 were real.
  Nearly 2 out of 3 alerts were noise, and it still only caught about 1 in 5 real bugs — the
  classic "too much noise, not enough signal" profile.
- **gosec on Go — Precision 0.294, Recall 0.116.** Similar story — mostly noise, low catch rate.
- **Semgrep on Java — Precision 0.857, Recall 0.140.** Good precision (6 of 7 alerts were real)
  but still only caught 14% of the real bugs.
- **Semgrep on Python — Precision 0.375, Recall 0.081.** Only 3 of 8 alerts were real, and it
  caught barely 8% of the real bugs — the weakest showing of the five.

### The pattern across all five rows: recall is bad everywhere

None of these scanners cracked 19% recall. That's not a knock on the scanners specifically — it's
what happens when you point a *generic community ruleset* at a corpus that deliberately includes
vulnerability classes no pattern-matcher can see, like "this function deletes an account with no
permission check" (Missing Authorization) or "this endpoint has no CSRF token check." Those
require understanding *intent* — what the code was supposed to do and didn't — not just
recognizing a risky-looking function call. A scanner without a specific rule for "authorization
check" simply cannot flag its absence.

So the low recall is really telling you: **generic scanners are strong on injection-style bugs
(eval, pickle, shell=True) and weak-to-blind on business-logic bugs.** That's a real, useful,
honest finding — exactly what this harness exists to surface. A scanner with custom rules tuned
to an organization's specific authorization patterns would score very differently on the same
corpus.

### Why some false positives aren't just noise

Several negative samples got flagged because
the negative sample differs from its vulnerable counterpart by *adding validation*, not by
removing a risky-looking API call — and syntactic/heuristic scanners often can't see that
difference:

- gosec's `G204` (subprocess with a variable argument) fires on `cwe-078`'s negative sample too,
  even though it uses a fixed argument list with `shell=False` — `G204` can't distinguish that
  from the vulnerable shell-string-concatenation variants.
- gosec's `G304` and `G107` (path/URL from a variable) similarly fire on the `cwe-022` and
  `cwe-918` negative samples, which do canonicalize/allowlist-check before use — the check itself
  is invisible to a purely syntactic rule.

This is exactly the signal [SC-006](../specs/001-java-go-python-corpus/spec.md) (negative samples
must be able to produce a measurable false-positive count) was designed to surface.

## Beyond sink proximity: flow-fidelity and MITRE ATT&CK/ATLAS mappings

The baseline metrics in the tables above measure sink proximity: did the scanner report an alert at or near the vulnerable sink? A scanner that flags every dangerous sink function without following dataflow scores high recall on depth samples, separated from real dataflow engines only by its false positives on path-sanitized negatives.

With Feature 007 (`specs/007-codeflows-partial-credit`), `tools/score_codeflows.py` adds flow-fidelity evaluation without modifying the baseline comparator (`tools/evaluate_scanner.py`):

```bash
python tools/score_codeflows.py --gold corpus/python/gold.sarif.json \
                                 --scanner /path/to/scanner.sarif.json \
                                 --tolerance 3
```

This inspects whether the scanner reported a SARIF `codeFlows` path matching the gold source and sink within line tolerance:
- `flow_matched`: Both source and sink endpoints matched within line tolerance.
- `flow_wrong_source`: Sink was matched, but reported flow originated from an incorrect location.
- `no_flow_reported`: Sink was flagged, but no `codeFlows` path was reported.

Additionally, every CWE class in the taxonomy is mapped to MITRE ATT&CK Enterprise and ATLAS technique IDs in [`corpus/TECHNIQUE_MAPPING.md`](../corpus/TECHNIQUE_MAPPING.md) (validated via `python tools/technique_mapping.py --validate`). `tools/score_codeflows.py` automatically includes a `by_technique` rollup aggregating TP, FP, and FN across mapped technique IDs (such as `T1190` Exploit Public-Facing Application and `T1059` Command and Scripting Interpreter).

## Statistical confidence intervals and effective sample size ($N_{\text{eff}}$)

All precision and recall metrics in this benchmark are binomial proportions estimated over small denominators. To quantify statistical uncertainty:
- **Exact Clopper-Pearson 95% confidence intervals** are computed for small strata ($n < 10$), ensuring rigorous coverage on single-digit sample sets (e.g. $n=1$ yields $[0.0000, 0.9750]$).
- **Wilson score intervals** are used for larger cohorts ($n \ge 10$).
- Pass the `--ci` flag to `tools/evaluate_scanner.py` to output confidence bounds.

Furthermore, because identical vulnerability patterns are ported across languages in this corpus, instances within the same template cluster exhibit intra-class correlation ($\rho \approx 0.45$). To prevent overestimating statistical power, effective sample sizes are calculated using design effect adjustments:
$$N_{\text{eff}} = \frac{N_{\text{nominal}}}{1 + (\bar{m} - 1)\rho}$$
With $N_{\text{nominal}} \approx 700$, average cluster size $\bar{m} \approx 2.24$, and design effect $\text{DEFF} \approx 1.558$, the effective sample size is $N_{\text{eff}} \approx 449.3$. `tools/stats.py --effective-n` and `tools/irt_calibration.py` (with Firth-penalized likelihood) natively account for this design effect.

## Reproducing this

```bash
python3 -m venv /tmp/scanner-venv && /tmp/scanner-venv/bin/pip install semgrep bandit
go install github.com/securego/gosec/v2/cmd/gosec@latest

/tmp/scanner-venv/bin/semgrep scan --config=p/security-audit --sarif \
  --output=/tmp/semgrep-python.sarif.json corpus/python
# then remap ruleId -> CWE-NNN using each rule's SARIF metadata before running:
python tools/evaluate_scanner.py --gold corpus/python/gold.sarif.json \
                                  --scanner /tmp/semgrep-python.remapped.sarif.json
```

No remapping script ships in `tools/` — deliberately, per Principle V above; write one for your
specific scanner, informed by how *that* scanner exposes CWE metadata.
