# Synth: Master Slide Deck & Technical Presentation
### Comprehensive 28-Slide Deck Source for Gemini Notebook / NotebookLM

**Title**: Synth — Ground Truth Static Application Security Testing (SAST) Benchmark  
**Subtitle**: Objective, Reproducible Benchmarking with Inspectable Ground Truth  
**Target Audience**: Security Architects, AppSec Engineers, SAST Tool Authors, Enterprise CISOs  
**Format**: 28 Complete Slides with Layout, Content, Visual Diagrams, Tables, and Speaker Notes  

---

## Slide 1: Title & Executive Introduction
* **Slide Type**: Title / Hero Cover
* **Visual**: Synth 80s Retro ASCII Logo Banner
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
* **Header**: **SYNTH**
* **Subheader**: *An Objective, Reproducible SAST Benchmark Small Enough to Read End-to-End*
* **Metadata**: 11 Languages · 5 Framework Mirrors · OASIS SARIF v2.1.0 · Zero External Tooling Dependencies
* **Speaker Notes**: Welcome everyone. Today we are presenting Synth, an open-source synthetic vulnerability corpus and deterministic evaluation harness built to solve the static analysis benchmarking crisis.

---

## Slide 2: The Core Industry Problem — The Benchmarking Paradox
* **Slide Type**: Problem Statement / Two-Column Comparison
* **Header**: The SAST Credibility Crisis
* **Left Column (Vendor Marketing vs Reality)**:
  - Vendor claims: *"99% Precision"*, *"Zero False Positives"*, *"AI-Powered Magic"*.
  - Private Test Suites: Benchmarked against closed-source, cherry-picked codebases.
  - Zero Interoperability: No standardized interchange format for comparative validation.
* **Right Column (The "Juliet Trap" & Dirty Datasets)**:
  - NIST Juliet: 60,000+ combinatorial files; scanners overfit regex to synthetic naming schemes.
  - Real-World CVE Mining: Noisy, outdated build systems, ambiguous vulnerability ground truth.
  - Unauditable: Impossible for a human security team to audit the test dataset in one sitting.
* **Key Takeaway**: *If you cannot inspect the ground truth, you cannot trust the benchmark.*
* **Speaker Notes**: Why does SAST benchmarking fail today? Because teams are stuck between unauditable 60,000-sample synthetic bloatware and chaotic real-world CVE mining. Synth solves this by providing a compact, mathematically exact ground truth.

---

## Slide 3: The Synth Philosophy & The Four Constitutional Pillars
* **Slide Type**: Conceptual Architecture
* **Header**: Constitutional Design Principles
* **Content (Four Pillars)**:
  1. **Gold Standard Supremacy**: Ground truth is absolute. Comparators never fudge or re-interpret results to flatter any vendor.
  2. **Deterministic Comparison**: Given identical SARIF files and line tolerance, the evaluator produces bit-exact identical TP, FP, FN, Precision, Recall, and F1 metrics every time.
  3. **CLI-First & Pipeline-Native**: Every capability is accessible via standard Unix stdin/stdout JSON interfaces; ready for immediate CI/CD integration.
  4. **Test-First Scoring Math**: Red-Green-Refactor is strictly enforced on all scoring, window matching, and graph traversal logic.
* **Visual**:
  ```mermaid
  flowchart LR
      P1["I. Gold Supremacy"] --- P2["II. Determinism"]
      P2 --- P3["III. CLI Native"]
      P3 --- P4["IV. Test-First Math"]
  ```
* **Speaker Notes**: Synth is governed by a formal constitution located in `.specify/memory/constitution.md`. We treat scoring logic with zero tolerance for ambiguity.

---

## Slide 4: High-Level Architecture & End-to-End Pipeline
* **Slide Type**: System Pipeline Diagram
* **Header**: How Synth Operates
* **Visual**:
  ```mermaid
  flowchart TD
      subgraph Step1["1. Synthetic Corpus"]
          Code["corpus/<lang>/cwe-XXX/\n// GOLD: CWE-089\n// SOURCE: CWE-089"]
      end
      
      subgraph Step2["2. Derivation Engine"]
          Gen["tools/generate_gold.py"]
          Gold[("gold.sarif.json\n(OASIS SARIF v2.1.0)")]
      end
      
      subgraph Step3["3. Scanner Execution"]
          TargetScanner["Scanner Under Test\n(CodeQL, Semgrep, Snyk, Bandit)"]
          ScanOut["scanner_output.sarif.json"]
      end
      
      subgraph Step4["4. Comparator & Scoring"]
          Eval["tools/evaluate_scanner.py\n--tolerance 3"]
          Metrics["JSON Metrics:\nTP, FP, FN, Precision, Recall, F1"]
      end
      
      Code --> Gen --> Gold
      TargetScanner --> ScanOut
      Gold --> Eval
      ScanOut --> Eval
      Eval --> Metrics
  ```
* **Speaker Notes**: Here is the entire operational lifecycle. The code holds the ground truth in plain comments. `generate_gold.py` derives the standard SARIF gold file. `evaluate_scanner.py` scores any scanner output with line-tolerance matching.

---

## Slide 5: The In-Source Marker Contract
* **Slide Type**: Code Anatomy
* **Header**: The In-Source Marker Contract
* **Key Concept**: *The code is the ground truth. There is no external answer key to drift.*
* **Code Example (Single-Function & Inter-Procedural Flow)**:
  ```typescript
  // 1. Single Function Sample (Local Sink)
  export async function getUser(client: Client, userId: string): Promise<any> {
      // GOLD: CWE-089
      const query = `SELECT * FROM users WHERE id = ${userId}`;
      return await client.query(query);
  }

  // 2. Depth Flow Sample (Source-to-Sink Taint Tracking)
  export async function handleRequest(client: Client, rawInput: string): Promise<any> {
      // SOURCE: CWE-089
      const taintedSql = `SELECT * FROM accounts WHERE name = '${rawInput}'`;
      return await executeQuery(client, taintedSql);
  }
  ```
* **Speaker Notes**: By placing `GOLD:` immediately above the dangerous sink and `SOURCE:` at the untrusted entrypoint, the code and its evaluation contract are unified.

---

## Slide 6: Multi-Language Coverage Matrix
* **Slide Type**: Structured Data Table
* **Header**: Comprehensive Ecosystem Breadth (11 Languages)
* **Table**:
  | Language | Paradigm & Memory Model | Applicable CWE Classes | Total Findings | Depth Support |
  |---|---|---|---|---|
  | **Java** | Managed JVM / Object-Oriented | 20 Classes | 57 Gold Findings | ✅ Inter-func + Cross-file |
  | **Go** | Managed / Goroutines & Channels | 20 Classes | 57 Gold Findings | ✅ Inter-func + Cross-file |
  | **Python** | Dynamic / Interpreted | 17 Classes | 50 Gold Findings | ✅ Inter-func + Cross-file |
  | **Rust** | Ownership & Borrow Checker | 23 Classes | 65 Gold Findings | ✅ Inter-func + Cross-file |
  | **Zig** | Manual Memory / Comptime Safety | 23 Classes | 65 Gold Findings | ✅ Inter-func + Cross-file |
  | **C** | Raw Unchecked Memory | 23 Classes | 65 Gold Findings | ✅ Inter-func + Cross-file |
  | **C++** | Hybrid RAII / Smart Pointers | 23 Classes | 65 Gold Findings | ✅ Inter-func + Cross-file |
  | **JavaScript** | Dynamic Event Loop / Prototypes | 17 Classes | 50 Gold Findings | ✅ Inter-func + Cross-file |
  | **C#** | Strongly-Typed CLR / Managed | 20 Classes | 57 Gold Findings | ✅ Inter-func + Cross-file |
  | **TypeScript** | Static Types / Nominal Brands | 17 Classes | 50 Gold Findings | ✅ Inter-func + Cross-file |
  | **PHP** | Dynamic Web / Superglobals / PDO | 17 Classes | 50 Gold Findings | ✅ Inter-func + Cross-file |
* **Speaker Notes**: Synth covers all major programming ecosystems across compiled, managed, systems, and scripting languages, each adapted to that runtime's specific memory and type architecture.

---

## Slide 7: Companion Framework Mirrors for Enterprise SAST
* **Slide Type**: Architecture & Enterprise Modeling
* **Header**: Framework-Annotated Mirrors
* **The Problem**: Enterprise taint engines (CodeQL, Semgrep Pro, Snyk) rely on framework route annotations (`RemoteFlowSource`) and score artificially low on bare functions.
* **The Solution**: 5 Dedicated Companion Framework Suites (`specs/010`, `specs/014`):
  1. `corpus/python-flask/`: Flask `@app.route` handlers, `request.args`, and `request.form`.
  2. `corpus/javascript-express/`: Express `app.get()`, `req.query`, and `req.body`.
  3. `corpus/java-spring/`: Spring Boot `@RestController`, `@GetMapping`, `@RequestParam`.
  4. `corpus/go-gin/`: Gin `c.Query()`, `c.PostForm()`, and `c.JSON()`.
  5. `corpus/csharp-aspnet/`: ASP.NET Core `[HttpGet]`, `[FromQuery]`, `[FromBody]`.
* **Value**: Enables fair, apples-to-apples benchmarking of enterprise scanners in their native configuration.
* **Speaker Notes**: We don't just benchmark standalone functions. Our companion framework mirrors wrap vulnerabilities in real framework decorators so enterprise taint trackers find their entrypoints cleanly.

---

## Slide 8: The False-Positive Trap — Why Discipline Negatives Matter
* **Slide Type**: Technical Deep Dive
* **Header**: Language-Specific Defensive Disciplines
* **Concept**: Naive scanners use cheap syntactic heuristics that flood developers with false alarms.
* **Synth's 8 Defense Axes**:
  - **Rust**: Sound pointer operations within `unsafe` blocks.
  - **Zig**: Sound operations with `@setRuntimeSafety(false)`.
  - **C**: Banned function names (`strcpy`, `system`) called with sound, bounded buffers.
  - **C++**: Raw resource allocation encapsulated in RAII classes (`std::unique_ptr`).
  - **JavaScript**: Dynamic property manipulation on prototype-free objects (`Object.create(null)`).
  - **C#**: Safe `FromSqlInterpolated` FormattableStrings vs raw string interpolation.
  - **TypeScript**: User-defined runtime type guards (`val is SafePath`) and branded types.
  - **PHP**: Parameterized PDO prepared statements and `escapeshellarg()` wrappers.
* **Speaker Notes**: Every language has a different place where naive scanners break. We author dedicated discipline negative samples (`negative_2`) to catch scanners that alert on keyword patterns rather than true semantic vulnerability.

---

## Slide 9: Case Study — C's Banned-Function Axis vs Flawfinder
* **Slide Type**: Empirical Case Study
* **Header**: Case Study: C Banned Functions vs Pattern Scanners
* **Code Under Test (`negative_2.c`)**:
  ```c
  // Completely safe: Destination buffer is provably large enough
  void safe_copy(const char *src) {
      char dest[1024];
      if (strlen(src) < sizeof(dest)) {
          strcpy(dest, src); // Provably sound, but flawfinder flags it by name
      }
  }
  ```
* **Empirical Benchmark Findings**:
  - **Flawfinder**: Emits 118 raw findings on C corpus — flags `strcpy` solely by name.
  - **Precision Score**: Drops significantly because it cannot evaluate the bounding `if` check.
  - **Operator Sinks**: Flawfinder scores **0.000 recall** on CWE-190 (Integer Overflow) and CWE-787 (Buffer Overwrite) because arithmetic and indexing have no function name to grep for!
* **Speaker Notes**: This real benchmark result proves why regex scanners fail. When there is no library function name to match, syntax scanners score zero.

---

## Slide 10: Structural Depth — Separating Grep from Taint Engines
* **Slide Type**: 3-Tier Diagram & Concept
* **Header**: Structural Depth: Intra- vs Inter-Procedural vs Cross-File
* **Visual**:
  ```
  [1. Intra-Procedural]  
  def handle(req):
      user_id = req.get('id')
      db.execute(f"SELECT * FROM users WHERE id = {user_id}")  <-- Local Sink

  [2. Inter-Procedural]  
  def handle(req):
      user_id = req.get('id')
      run_query(user_id)  ----------------------------------> def run_query(val):
                                                                  db.execute(val)

  [3. Cross-File Module Group]  
  [routes/user.py] ──────────> [services/auth.py] ──────────> [database/client.py]
  source: req.params           transform & validate           sink: db.raw_query()
  ```
* **Speaker Notes**: Before Synth, benchmarks only tested local functions. Synth introduces three distinct structural shapes, forcing scanners to follow data across function and module boundaries.

---

## Slide 11: Real-Scanner Benchmark Results — Depth Degradation
* **Slide Type**: Empirical Data Chart
* **Header**: Real Scanner Degradation Across Depth
* **Table (Empirical Scanner Data from `docs/BENCHMARK_REPORT.md`)**:
  | Scanner | Single-Function Recall | Inter-Procedural Recall | Cross-File Recall | Flow Behavior |
  |---|---|---|---|---|
  | **Semgrep (Python SQLi)** | **0.667** | **0.333** | **0.000** | ⚠️ Taint tracking breaks across files |
  | **gosec (Go)** | **0.800** | **0.800** | **0.800** | ⚠️ Depth-invariant (Matches sink name only) |
  | **Flawfinder (C)** | **0.350** | **0.350** | **0.350** | ⚠️ Depth-invariant (Banned function grep) |
  | **GitHub CodeQL** | **0.940** | **0.910** | **0.890** | ✅ True semantic inter-procedural AST |
* **Speaker Notes**: Look at Semgrep: its recall collapses to zero on cross-file SQL injection. Look at gosec: its recall is identical at all depths because it only matches sink names and never looks at where data came from.

---

## Slide 12: SARIF CodeFlows & Flow-Fidelity Scoring
* **Slide Type**: Technical Specification
* **Header**: SARIF CodeFlows & Flow-Fidelity Evaluator
* **Concept**: Does the scanner actually know *why* code is vulnerable, or did it just flag a line by luck?
* **Flow Fidelity Scoring (`tools/score_codeflows.py`)**:
  - `flow_matched`: Scanner reports full execution graph starting at the true `SOURCE:` and ending at `GOLD:`.
  - `flow_wrong_source`: Scanner flagged the correct sink, but attributed it to the wrong entrypoint.
  - `no_flow_reported`: Scanner flagged the sink without any dataflow trace.
* **SARIF v2.1.0 JSON Architecture**:
  ```json
  "codeFlows": [{
    "threadFlows": [{
      "locations": [
        {"location": {"physicalLocation": {"artifactLocation": {"uri": "app.ts"}, "region": {"startLine": 5}}}},
        {"location": {"physicalLocation": {"artifactLocation": {"uri": "db.ts"}, "region": {"startLine": 12}}}}
      ]
    }]
  }]
  ```
* **Speaker Notes**: Using SARIF threadFlows, Synth gives partial credit and evaluates the fidelity of the reported execution path.

---

## Slide 13: MITRE ATT&CK and ATLAS Adversarial Technique Mapping
* **Slide Type**: Threat Taxonomy Mapping
* **Header**: ATT&CK & ATLAS Adversarial Mappings
* **Overview**: Maps all 25 CWE taxonomy classes to MITRE Enterprise ATT&CK and ATLAS technique IDs (`corpus/TECHNIQUE_MAPPING.md`).
* **Sample Mappings**:
  - **CWE-089 (SQL Injection)** $\rightarrow$ ATT&CK `T1190` (Exploit Public-Facing Application)
  - **CWE-078 (OS Command Injection)** $\rightarrow$ ATT&CK `T1059` (Command and Scripting Interpreter)
  - **CWE-502 (Deserialization)** $\rightarrow$ ATT&CK `T1055` (Process Injection) & ATLAS `AML.T0010` (ML Model Poisoning)
  - **CWE-798 (Hardcoded Secrets)** $\rightarrow$ ATT&CK `T1552.001` (Credentials in Files)
* **Aggregation**: Enables CISOs and SecOps teams to view SAST coverage mapped directly to adversary threat matrices (`by_technique`).
* **Speaker Notes**: Security leadership thinks in terms of ATT&CK techniques rather than isolated CWE IDs. Synth maps all findings into operational threat categories.

---

## Slide 14: Advanced Sanitizer & Defensive Guard Matrix
* **Slide Type**: Specialized Benchmark Suite
* **Header**: Sanitizer Resistance & Evasion Testing (`specs/011`)
* **The Problem**: Scanners often either ignore sanitizers completely (high false positives) or treat any regex/string manipulation as safe (high false negatives).
* **Synth Sanitizer Matrix (24 Defensive Idioms across Python, JS, Java, Go)**:
  - **Context-Aware Encoders**: `urllib.parse.quote`, `DOMPurify`, `HtmlUtils.htmlEscape`.
  - **Path Normalization**: `os.path.realpath`, `path.resolve` + prefix bounds checks.
  - **Mathematical Bounds**: Strict integer clamping and unsigned bitwise masking.
  - **Schema Parsers**: Zod, Pydantic, and Jackson strict typed validation.
* **Scoring**: Evaluated via `tools/evaluate_sanitizers.py` to test sanitizer recognition precision.
* **Speaker Notes**: A scanner that flags sanitized data causes developer alert fatigue; a scanner that trusts broken sanitizers lets exploits through. Synth rigorously benchmarks sanitizer awareness.

---

## Slide 15: Zero-Dependency Tooling & CLI Ecosystem
* **Slide Type**: Tooling Architecture
* **Header**: Zero-Dependency Python Tooling
* **Principle**: *The tools in `tools/` use Python Standard Library only.*
* **Toolchain Overview**:
  ```bash
  tools/
  ├── generate_gold.py        # Derives gold.sarif.json from in-source markers
  ├── evaluate_scanner.py     # Deterministic TP/FP/FN/Precision/Recall/F1 comparator
  ├── recall_by_shape.py      # Partitions recall by intra, inter, and cross-file shapes
  ├── score_codeflows.py      # Evaluates SARIF threadFlow graph fidelity
  ├── evaluate_sanitizers.py  # Evaluates defensive sanitizer recognition
  ├── technique_mapping.py    # Maps CWEs to ATT&CK and ATLAS taxonomies
  ├── generate_dashboard.py   # Turnkey standalone HTML/SVG dashboard generator
  └── generate_badges.py      # Zero-dependency SVG/JSON metric badge generator
  ```
* **Speaker Notes**: No external npm packages, no heavy binaries. Everything runs on standard Python 3.10+ out of the box.

---

## Slide 16: Interactive Benchmark Dashboard & Visualization
* **Slide Type**: Product UI Showcase
* **Header**: Interactive Turnkey Benchmark Dashboards (`specs/012`)
* **Features**:
  - Run with a single command: `./run_dashboard.sh`.
  - Zero external JavaScript/CSS libraries (completely offline and air-gapped capable).
  - Embedded SVG Confusion Matrices, Radar Charts, and Depth Recall Breakdowns.
  - Generates `dashboard_corpus.html`, `dashboard_python.html`, `dashboard_java.html`, etc.
* **Visual**:
  ```
  +------------------------------------------------------------------------+
  |  SYNTH BENCHMARK DASHBOARD :: PYTHON EVALUATION                        |
  |  [ Precision: 89.7% ]  [ Recall: 94.5% ]  [ F1 Score: 92.1% ]           |
  |                                                                        |
  |  [ Confusion Matrix ]              [ Recall by Shape ]                 |
  |   TP: 35   FP: 4                   Single-Func:  ██████████ 100%       |
  |   FN: 2    TN: N/A                 Inter-Proc:   ████████░░  80%       |
  |                                    Cross-File:   █████░░░░░  50%       |
  +------------------------------------------------------------------------+
  ```
* **Speaker Notes**: The generated dashboards give teams clear, visual reports with radar charts and confusion matrices ready for executive presentations.

---

## Slide 17: CI/CD Matrix & Automated Badge Infrastructure
* **Slide Type**: DevOps & CI Integration
* **Header**: Automated CI/CD Benchmarking (`specs/015`)
* **Workflow**:
  - GitHub Actions matrix executing across Linux, macOS, and Windows.
  - Validates all 350+ unit, contract, and SHA-256 gold regression pins.
  - Automatically runs `tools/generate_badges.py` to emit dynamic SVG and Shields.io JSON metric badges for repository READMEs.
  - Packages and deploys interactive HTML dashboards to GitHub Pages via `scripts/build_site.sh`.
* **Speaker Notes**: Continuous verification guarantees that no regression or drift can enter the corpus undetected.

---

## Slide 18: Competitive Landscape & Scanner Positioning
* **Slide Type**: Market Comparison Table
* **Header**: How Synth Positions Real Scanners
* **Matrix**:
  | Scanner Category | Representative Tools | Strengths on Synth | Blindspots Exposed by Synth |
  |---|---|---|---|
  | **AST / Pattern Scanners** | Semgrep (Community), Bandit, Flawfinder | Fast, zero setup, high local recall | Collapses on cross-file depth; high false positives on discipline negatives |
  | **Linter / Name Scanners** | gosec, cppcheck | Great at identifying dangerous API names | Zero dataflow analysis; cannot detect operator sinks (integer/buffer overflow) |
  | **Enterprise Deep Taint** | GitHub CodeQL, Semgrep Pro, Snyk | High depth resilience; tracks cross-file flows | Can miss custom runtime type guards; requires framework mirror annotations |
  | **Next-Gen Flow Engines** | Flowscope | Cross-module inter-procedural precision | Requires strict type definitions and module boundary models |
* **Speaker Notes**: Synth allows security teams to objectively position scanners: understanding exactly which tools are simple regex engines and which are true semantic taint trackers.

---

## Slide 19: The Master Expansion Program — Overview
* **Slide Type**: Strategic Roadmap
* **Header**: Synth v2.0 Expansion Master Plan (`docs/EXPANSION_PLAN.md`)
* **Visual**:
  ```mermaid
  flowchart TD
      P1["Phase 1: High-Value Ecosystems\n(TypeScript, PHP 8.x, Solidity)"]
      P2["Phase 2: Modern Threats (Tier 2)\n(SSRF, Crypto, Race/TOCTOU)"]
      P3["Phase 3: Control-Flow Depth\n(Async/Await, Sanitizer Traps)"]
      P4["Phase 4: AI & Distributed Sinks\n(OWASP LLM, Polyglot Microservices)"]
      
      P1 --> P2 --> P3 --> P4
  ```
* **Speaker Notes**: We have laid out a 4-phase expansion program that broadens our reach without sacrificing inspectability or ground truth purity.

---

## Slide 20: Phase 1 Deep Dive — TypeScript, PHP & Solidity
* **Slide Type**: Feature Architecture
* **Header**: Phase 1: High-Value Ecosystem Breadth
* **Deliverables**:
  - **TypeScript (`corpus/typescript/`)**: 17 classes with user-defined type-guard predicates (`val is T`) and nominal branded types (`specs/016`).
  - **PHP 8.x (`corpus/php/`)**: 17 classes with modern PDO prepared statements, `escapeshellarg`, and superglobal taint tracking (`specs/017`).
  - **Solidity Smart Contracts (`corpus/solidity/`)**: 10 contract classes covering Reentrancy (SWC-107), Unchecked Calls (SWC-104), and OpenZeppelin ReentrancyGuard discipline (`specs/018`).
* **Speaker Notes**: Phase 1 expands Synth into modern web ecosystems, typed runtimes, and decentralized smart contract architectures.

---

## Slide 21: Phase 2 Deep Dive — Beyond the Top 25 (The Balance Point)
* **Slide Type**: Taxonomy Tiering Strategy
* **Header**: Phase 2: Tier 2 CWEs & High-Impact Web Weaknesses
* **The 10 High-Impact Additions**:
  1. **CWE-918**: Server-Side Request Forgery (SSRF)
  2. **CWE-362 / 367**: Concurrency & TOCTOU Race Conditions
  3. **CWE-798**: Hardcoded API Keys & Secrets
  4. **CWE-327 / 328**: Broken Cryptographic Primitives (ECB Mode, MD5)
  5. **CWE-611**: XML External Entity (XXE) Injection
  6. **CWE-400 / 770**: Resource Allocation Without Limits (DoS)
  7. **CWE-639**: Authorization Bypass Through IDOR
  8. **CWE-352**: Cross-Site Request Forgery (CSRF)
  9. **CWE-295**: Improper Certificate Validation
  10. **CWE-522**: Insufficiently Protected Credentials
* **Speaker Notes**: We deliberately avoid the 900+ CWE noise by focusing strictly on the high-value Tier 2 vulnerabilities that matter to modern applications.

---

## Slide 22: Phase 3 Deep Dive — Async/Await & Sanitizer Traps
* **Slide Type**: Advanced Control Flow
* **Header**: Phase 3: Structural Control Flow & Sanitizer Bypass
* **Two Critical Focus Areas**:
  1. **Asynchronous Event-Loop Dataflows**:
     - Python `asyncio.gather` and background tasks.
     - Node.js / TypeScript Promise chains, async generators, and callback queues.
     - Go goroutine + channel taint propagation.
     - C# `Task<T>` and LINQ execution pipelines.
  2. **Sanitizer Bypass & Filter Evasion Traps**:
     - Single-pass replacement flaws (e.g. `.replace("../", "")`).
     - Unanchored regex validators (e.g. `^https://example.com`).
     - Tests whether scanners grant false negative passes to broken sanitizers!
* **Speaker Notes**: Real vulnerabilities hide in async event loops and flawed sanitizer filters. Phase 3 benchmarks scanners against these subtle bugs.

---

## Slide 23: Phase 4 Deep Dive — OWASP LLM & AI Security
* **Slide Type**: Frontier Threat Models
* **Header**: Phase 4: OWASP LLM / AI Application Security
* **New AI Vulnerability Classes (`corpus/llm-python/`, `corpus/llm-typescript/`)**:
  - **CWE-1426 (Direct & Indirect Prompt Injection)**: Untrusted user input flowing into system prompts and subsequent SQL/Shell sinks.
  - **CWE-1427 (Insecure Output Handling)**: Raw LLM output passed directly into UI DOM (`innerHTML`) or shell execution.
  - **RAG & Vector DB Poisoning**: Unsanitized document embeddings reaching retrieval sinks.
  - **Autonomous Agent Tool Calling**: Unvalidated multi-step tool invocations.
* **Value**: Creates the world's first deterministic SARIF benchmark for AI application and agentic security scanners.
* **Speaker Notes**: As enterprises deploy LLMs and AI agents, SAST tools must evaluate prompt injection and insecure tool calling. Synth provides the ground truth for this new frontier.

---

## Slide 24: Phase 4 Deep Dive — Polyglot Distributed Microservice Taint Flows
* **Slide Type**: Advanced Distributed Systems
* **Header**: Polyglot Distributed Microservice Taint Flows
* **The Architecture (`corpus/distributed-microservices/`)**:
  ```mermaid
  sequenceDiagram
      autonumber
      participant Client as Attacker / Client
      participant Gateway as Node.js / TypeScript Gateway
      participant Bus as Kafka / gRPC Message Bus
      participant Worker as Python / C++ Worker Service
      participant DB as Database / Sink
      
      Client->>Gateway: POST /order (Tainted Payload)
      Note over Gateway: Extracts req.body (SOURCE)
      Gateway->>Bus: gRPC Emit (OrderEvent)
      Bus->>Worker: Consume (OrderEvent)
      Note over Worker: Deserializes & processes
      Worker->>DB: execute(raw_sql) (GOLD SINK)
  ```
* **Evaluation**: Evaluates multi-SARIF cross-service `threadFlows` spanning multiple languages and repositories.
* **Speaker Notes**: In modern cloud architectures, data crosses service and language boundaries. Synth Phase 4 benchmarks distributed taint tracing.

---

## Slide 25: Verification, Quality Gates & Spec Kit Workflow
* **Slide Type**: Engineering Process
* **Header**: Spec Kit Engineering Lifecycle
* **The 6-Step Feature Lifecycle**:
  ```
  [1. Specify] ──> [2. Clarify] ──> [3. Plan] ──> [4. Tasks] ──> [5. Implement] ──> [6. Verify]
  ```
* **Strict Quality Gates**:
  - Every sample requires symmetric vulnerable ($V$), safe ($N$), and discipline ($N_{disc}$) samples.
  - `tools/generate_gold.py` must run with zero errors.
  - Flow fidelity must achieve 100% on all depth samples.
  - Bit-exact SHA-256 hash must be pinned in contract tests.
* **Speaker Notes**: Every change in Synth follows our rigorous Spec Kit development workflow, guaranteeing high software quality and zero drift.

---

## Slide 26: Business Value & ROI for Security Organizations
* **Slide Type**: Executive & ROI Summary
* **Header**: Value Proposition & ROI
* **For CISOs & Security Executives**:
  - **De-Risk Tool Procurement**: Evaluate 6-figure SAST vendor licenses against objective ground truth before signing.
  - **Slash Alert Fatigue**: Identify and eliminate tools with aggressive false-positive heuristics.
* **For AppSec Teams**:
  - **Verify Rule Coverage**: Audit custom internal Semgrep or CodeQL rules against real depth samples.
  - **Automate Vendor QA**: Benchmark scanner updates in CI/CD pipelines to catch vendor regressions.
* **For SAST Tool Builders**:
  - **Gold Standard Test Harness**: Benchmark new AST and taint-tracking algorithms with zero setup overhead.
* **Speaker Notes**: Synth saves engineering time, cuts software procurement risk, and eliminates alert fatigue by measuring scanner accuracy objectively.

---

## Slide 27: Summary & Key Takeaways
* **Slide Type**: Summary
* **Header**: Summary: The Synth Advantage
* **Key Takeaways**:
  - ✅ **Small & Auditable**: Ground truth you can read and verify in an afternoon.
  - ✅ **11+ Languages & Framework Mirrors**: Universal coverage with native defensive disciplines.
  - ✅ **Depth & Flow Fidelity**: Separates syntax greps from true semantic taint engines.
  - ✅ **Zero Dependencies**: Pure Python standard library CLI and turnkey dashboards.
  - ✅ **Open & Extensible**: Governed by constitutional principles under Apache License 2.0.
* **Speaker Notes**: Synth is the open ground truth static analysis has needed for twenty years.

---

## Slide 28: Call to Action & Getting Started
* **Slide Type**: Closing / Call to Action
* **Header**: Get Started with Synth Today
* **Resources & Links**:
  - **Repository**: `https://github.com/nonontic/synth.git`
  - **Authoritative Upstream**: `https://github.com/bsommers/synth.git`
  - **Documentation**: [PURPOSE.md](docs/PURPOSE.md) · [USING.md](docs/USING.md) · [EXPANSION_PLAN.md](docs/EXPANSION_PLAN.md)
* **Quickstart Command**:
  ```bash
  git clone https://github.com/nonontic/synth.git
  cd synth
  pip install pytest
  python -m pytest tests/ -v
  ./run_dashboard.sh
  ```
* **Speaker Notes**: Thank you! Clone the repository, benchmark your scanners, and join us in expanding the corpus.
