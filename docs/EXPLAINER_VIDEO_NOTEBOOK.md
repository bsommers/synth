# Synth: 10-Minute Deep Dive Video & Audio Overview Script
### Source Document for Gemini Notebook / NotebookLM Generation

**Topic**: Synth — Synthetic Vulnerability Corpus & Gold SARIF Evaluation Harness  
**Target Runtime**: 10:00 (600 seconds)  
**Format**: Multi-speaker technical deep dive / video documentary script with timed segments, visual storyboard cues, and core architectural concepts.

---

## [00:00 - 01:00] Part 1: The SAST Credibility Crisis & The Ground Truth Paradox

### Visual Storyboard
* **00:00 - 00:20**: Montage of cybersecurity vendor marketing pages displaying bold claims: *"99% Detection Rate"*, *"Zero False Positives"*, *"AI-Powered Code Security"*. Red question marks flash over the metrics.
* **00:20 - 00:45**: Split-screen diagram comparing two extremes:
  - *Left*: The "Juliet Trap" — a 60,000-sample chaotic labyrinth of repetitive synthetic code where vendors overfit regex patterns.
  - *Right*: Real-world dirty data — CVE repositories full of ambiguous labels, missing dependencies, and impossible-to-reproduce build systems.
* **00:45 - 01:00**: The Synth 80s retro ASCII logo renders on a CRT terminal monitor, clearing the noise:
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

### Narration / Talking Points
* **Host A**: "If you've ever bought or configured a static application security testing (SAST) tool, you’ve seen the vendor slides: 'Catches 95% of vulnerabilities,' 'industry-leading low false positives.' But here is the dirty secret of application security: **those numbers are almost entirely unverifiable**."
* **Host B**: "Right. Vendors either benchmark against their own closed, cherry-picked rule suites, or they run against massive 60,000-sample synthetic suites like NIST Juliet where scanners just memorize function names without doing any real dataflow analysis."
* **Host A**: "And that brings us to the core mission of **Synth**. Synth was built to answer a simple, radical question: *What if you had an objective, mathematically deterministic SAST benchmark with a ground truth small enough that a single human engineer could read and audit every single line in an afternoon?*"
* **Host B**: "No vendor cooperation required. No private test suites. Just raw code, standard SARIF output, and absolute mathematical truth."

---

## [01:00 - 02:30] Part 2: What Synth Is — Architecture & Core Design

### Visual Storyboard
* **01:00 - 01:40**: Architectural Flow Diagram:
  ```mermaid
  flowchart LR
      subgraph Corpus["Synthetic Corpus (11+ Languages)"]
          Vuln["vuln_variant_1.py\n// GOLD: CWE-089"]
          Neg["negative_1.py\n(Safe Parameterization)"]
          Discipline["negative_2.py\n(Defensive Boundary)"]
      end
      
      subgraph Engine["Deterministic Engine"]
          Gen["tools/generate_gold.py"]
          GoldSARIF[("gold.sarif.json\n(OASIS SARIF v2.1.0)")]
          Eval["tools/evaluate_scanner.py\n(Tolerance Window = 3)"]
      end
      
      subgraph Scanner["Scanner Under Test"]
          AnyScanner["Any SAST Tool\n(CodeQL, Semgrep, Snyk, Bandit)"]
          ScanSARIF["scanner_output.sarif.json"]
      end
      
      Corpus --> Gen --> GoldSARIF
      AnyScanner --> ScanSARIF
      GoldSARIF --> Eval
      ScanSARIF --> Eval
      Eval --> Metrics["TP, FP, FN, Precision, Recall, F1"]
  ```
* **01:40 - 02:30**: Code closeup showing the **In-Source Marker Contract**:
  ```python
  # GOLD: CWE-089
  cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
  ```

### Narration / Talking Points
* **Host A**: "Synth is composed of two elegant, interlocking parts:
  1. A curated synthetic vulnerability corpus across **11 languages** (Java, Go, Python, Rust, Zig, C, C++, JavaScript, C#, TypeScript, and PHP), paired with companion framework mirrors like Flask, Spring Boot, Gin, Express, and ASP.NET Core.
  2. A zero-dependency evaluation harness that ingests industry-standard OASIS SARIF v2.1.0 and performs exact line-tolerance matching."
* **Host B**: "And notice the most important architectural choice: **The code itself is the single source of truth**. You don't maintain a separate JSON answer key that slowly drifts out of date. You put a comment `// GOLD: CWE-089` on the line immediately above the dangerous sink. The tool `generate_gold.py` scans the code and mathematically derives `gold.sarif.json`."
* **Host A**: "Every gold file has its SHA-256 hash cryptographically pinned in contract tests. If someone changes a sample by even one space, the entire CI test suite fails until the change is formally verified."

---

## [02:30 - 04:30] Part 3: The Secret Weapon — Language-Specific Defensive Disciplines

### Visual Storyboard
* **02:30 - 03:15**: Comparison Matrix of 8 Language Safety Boundaries:
  | Language | What Gates Danger | Cheap Heuristic a Naive Scanner Uses | Synth Discipline Test |
  |---|---|---|---|
  | **Rust** | `unsafe` keyword | Flags every `unsafe { ... }` block | Sound pointer math inside `unsafe` block |
  | **Zig** | `@setRuntimeSafety(false)` | Flags every safety-disabled block | Sound unchecked buffer access |
  | **C** | *Nothing* (Ungated) | Flags library names: `strcpy`, `system` | Safe bounded `strcpy` with exact buffer sizes |
  | **C++** | RAII & Destructors | Flags manual pointers & `delete` | Encapsulated `std::unique_ptr` lifetime management |
  | **JavaScript** | Prototype Chain | Flags dynamic property access `obj[key]` | Safe `Object.create(null)` & `Map` lookups |
  | **C#** | Strong Types & CLR | Flags string interpolation `$"..."` | Parameterized `FromSqlInterpolated` FormattableString |
  | **TypeScript** | Type Predicates | Flags dynamic casts or ignores guards | Runtime type guards `val is ValidatedType` & Branded Types |
  | **PHP** | Superglobals & PDO | Flags raw superglobals `$_GET` | Prepared PDO statements & `escapeshellarg` |

* **03:15 - 04:30**: Code snippet comparison: Unsafe vs Type-Guarded TypeScript.

### Narration / Talking Points
* **Host B**: "Now let's talk about what makes Synth totally different from standard benchmarks. In the real world, bad static analyzers don't just miss bugs—they drown developers in **false positives** by using cheap syntactic shortcuts."
* **Host A**: "Exactly! For example, in C, there is no `unsafe` keyword. Tools like Flawfinder literally just grep for the word `strcpy` or `system`. If you write a completely safe `strcpy` into a 1024-byte buffer with a known 5-byte literal, Flawfinder still screams at you."
* **Host B**: "Synth models this with **Discipline Negative Samples** (`negative_2`). For every language, Synth identifies that language's specific structural trap:
  - In Rust, it tests if a scanner flags sound `unsafe` blocks.
  - In C++, it tests if a scanner recognizes RAII smart pointer encapsulation.
  - In C#, it tests if a scanner knows the difference between raw string interpolation and a safe `FromSqlInterpolated` FormattableString.
  - In TypeScript, it tests if a scanner respects custom runtime type guards (`val is SafePath`)."
* **Host A**: "If a scanner uses a cheap keyword heuristic, Synth catches it red-handed and dockets an attributable False Positive."

---

## [04:30 - 06:30] Part 4: Depth & Flow Fidelity — Exposing the Sinks vs. Taint Engines

### Visual Storyboard
* **04:30 - 05:15**: 3-Tier Sample Shape Progression:
  ```
  [Level 1: Intra-procedural]  source() ---> [same function] ---> sink()
  [Level 2: Inter-procedural]  source() ---> helper_fn()  ---> sink()
  [Level 3: Cross-File Depth]  router.ts ---> service.ts ---> database.ts (sink)
  ```
* **05:15 - 06:00**: Real Benchmark Degradation Chart (from `docs/BENCHMARK_REPORT.md`):
  * **Semgrep Python SQLi**: Drops from **0.667** (single function) down to **0.000** (cross-file).
  * **Gosec (Go)**: Flat recall across all depths (revealing it matches sink names, not dataflow).
  * **CodeQL / Flowscope**: Maintains high recall across depth, but CodeQL drops on custom sanitizers.
* **06:00 - 06:30**: SARIF `codeFlows` Source-to-Sink Thread Flow visualization.

### Narration / Talking Points
* **Host A**: "This brings us to Synth’s biggest revelation: **The Depth Degradation Curve**."
* **Host B**: "Before Synth introduced multi-tier depth samples, every benchmark sample was a single self-contained function. A scanner with zero dataflow analysis—just a fancy regex searching for `os.system`—could get a 100% score."
* **Host C**: "Synth changed the game with three structural shapes:
  1. *Single Function*: Local baseline.
  2. *Inter-Procedural*: Source and sink separated across function calls.
  3. *Cross-File*: Source in the web handler, transformed in a business service, reaching the sink in a database module."
* **Host A**: "And look at what happened when we ran real scanners against it! Semgrep’s SQL injection recall plummeted from 67% on local functions down to **zero percent** the second the call crossed a file boundary. Flawfinder scored zero across all operator-sink classes like integer overflows and buffer indexing because it only knows how to match function names."
* **Host B**: "And with `tools/score_codeflows.py`, Synth validates whether a scanner’s SARIF output actually traces the exact execution graph from source to sink or just guesses the sink line."

---

## [06:30 - 08:30] Part 5: Zero Dependencies, Turnkey Tools & Live CI Dashboards

### Visual Storyboard
* **06:30 - 07:15**: Terminal demo showing one-liner CLI runs:
  ```bash
  # Evaluate any scanner in 200 milliseconds
  python tools/evaluate_scanner.py --gold corpus/python/gold.sarif.json --scanner semgrep.sarif.json
  
  # Generate self-contained HTML/CSS/SVG interactive dashboards
  ./run_dashboard.sh
  ```
* **07:15 - 08:00**: Tour of the generated interactive HTML dashboard (`dashboard_python.html`, `dashboard_corpus.html`), featuring SVG radar charts, confusion matrices, and depth breakdown bars with zero external network requests.
* **08:00 - 08:30**: GitHub Actions CI workflow running 356 unit and contract tests in under 3 seconds.

### Narration / Talking Points
* **Host A**: "One of the most refreshing aspects of Synth is its strict architectural purity. The entire toolchain in `tools/` uses **Python Standard Library only**. No node_modules, no heavyweight dependencies, no Docker containers required to run a benchmark."
* **Host B**: "You clone the repo, run `python -m pytest tests/`, and in less than 3 seconds, all 350+ mathematical contracts, gold pins, and discipline suites execute."
* **Host A**: "And you can run `./run_dashboard.sh` to generate complete, interactive HTML dashboards with embedded SVG charts, confusion matrices, and per-CWE heatmaps that you can open directly in any browser offline."

---

## [08:30 - 10:00] Part 6: The Frontier Roadmap & Final Verdict

### Visual Storyboard
* **08:30 - 09:15**: The 4-Phase Expansion Roadmap Diagram:
  * *Phase 1*: Ecosystem Breadth (TypeScript, PHP, Solidity).
  * *Phase 2*: Modern Threats (SSRF, Concurrency/TOCTOU, Crypto primitives).
  * *Phase 3*: Control-Flow Depth (Async/await event loops, broken sanitizer bypasses).
  * *Phase 4*: Frontier Security (OWASP LLM Top 10, Distributed Polyglot Microservices).
* **09:15 - 10:00**: Summary key takeaways on screen:
  * *100% Deterministic & Auditable*
  * *11+ Languages with Native Safety Disciplines*
  * *Open Standard OASIS SARIF v2.1.0*
  * *Apache 2.0 Open Source*

### Narration / Talking Points
* **Host B**: "So where is Synth heading next? We've published the master roadmap in `docs/EXPANSION_PLAN.md`."
* **Host A**: "We’re expanding into **Solidity smart contracts**, **async/await event-loop dataflows**, **broken sanitizer bypass matrices**, and modern frontier domains like the **OWASP LLM Top 10** for AI agent prompt injection and insecure output sinks."
* **Host B**: "Whether you are a security team selecting enterprise SAST tools, an AppSec researcher verifying taint algorithms, or a developer building the next generation of static analysis engines, Synth provides the only transparent, reproducible benchmark available today."
* **Host A**: "Check out the repo at `github.com/nonontic/synth`, run the tests, and see what your scanners are *really* catching."
