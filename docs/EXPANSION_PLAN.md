# Synth Corpus Expansion: Strategic Roadmap & Execution Plan

**Version**: 1.0.0  
**Status**: Ready for Execution  
**Target Milestone**: Synth v2.0 Modular Expansion Program  

---

## 1. Executive Summary & Philosophy

Synth's core value proposition is **inspectable ground truth**: providing an objective, deterministic, reproducible benchmark for static application security testing (SAST) engines that is *"small enough to read end to end."*

This expansion program scales Synth along **4 orthogonal dimensions** without falling into the "Juliet Trap" (combinatorial bloat of trivial pattern matches that destroy human auditability).

### The Five Expansion Axes
1. **Axis 1 (Ecosystem Breadth)**: Languages with distinct memory/type safety models (TypeScript, PHP 8+, Rust Async/Wasm, Solidity).
2. **Axis 2 (Execution Depth & Control Flow)**: Async/await event loops, closures, promises, stream pipelines, and race conditions (TOCTOU).
3. **Axis 3 (Modern Threat Taxonomies)**: MITRE On-The-Cusp (SSRF, Crypto, Race Conditions), OWASP Top 10 Web/API, and OWASP LLM/GenAI Top 10.
4. **Axis 4 (Distributed & Polyglot Flows)**: Cross-boundary taint tracing across microservices (e.g. Node.js -> Go gRPC -> Python Worker).
5. **Axis 5 (Low-Level Binary & Assembly SAST)**: Assembly language suites (x86_64, ARM64, WASM/WAT) evaluating static disassembler/binary taint analyzers.

---

## 2. MITRE CWE Scope: The Balance Point

MITRE catalogues 900+ Common Weakness Enumerations. Synth deliberately **does not** attempt to cover all 900+ CWEs for the following architectural reasons:
* **Abstract Categories & Pillars** (e.g., CWE-707, CWE-664) are conceptual umbrellas, not actionable source-code sinks.
* **Hardware & Architectural Weaknesses** (e.g., CWE-1194 Hardware, CWE-306 Missing Auth Architecture) cannot be assessed by code-level SAST taint engines.
* **Combinatorial Noise**: Juliet-style 60,000-sample suites encourage pattern-matching overfitting rather than deep semantic analysis.

### The Synth Balanced Tiering
* **Tier 1 (The Core 25)**: MITRE CWE Top 25 Most Dangerous Weaknesses (Complete for 9 languages).
* **Tier 2 (On-The-Cusp & High-Impact Web - 10 CWEs)**:
  - CWE-918 (Server-Side Request Forgery / SSRF)
  - CWE-362 / CWE-367 (Race Conditions / TOCTOU)
  - CWE-798 (Hardcoded Credentials & Sensitive Secrets)
  - CWE-327 / CWE-328 (Broken / Reversible Cryptographic Primitives)
  - CWE-611 (XML External Entity / XXE Injection)
  - CWE-400 / CWE-770 (Resource Allocation Without Limits / DoS)
  - CWE-639 (Authorization Bypass Through User-Controlled Key / IDOR)
  - CWE-352 (Cross-Site Request Forgery / CSRF)
  - CWE-295 (Improper Certificate Validation)
  - CWE-522 (Insufficiently Protected Credentials)
* **Tier 3 (Domain-Specific Emerging Vulnerabilities)**:
  - **OWASP LLM Top 10**: CWE-1426 (Prompt Injection), CWE-1427 (Insecure Output Handling).
  - **Smart Contract Weaknesses (SWC/DASP)**: Reentrancy (SWC-107), Unchecked Low-Level Calls (SWC-104), Timestamp Dependency.
  - **Low-Level Assembly & Binary Weaknesses**: Stack-based overflow (CWE-121), ROP gadget clobbering, Unchecked Linear Memory Bounds (CWE-119/125 in WASM).

---

## 3. Phased Execution Roadmap

```mermaid
flowchart TD
    subgraph Phase1["Phase 1: High-Value Ecosystem Breadth (✅ Complete)"]
        P1A["Subphase 1.1: TypeScript / Bun (✅)"]
        P1B["Subphase 1.2: PHP 8.x / Modern Web (✅)"]
        P1C["Subphase 1.3: Solidity Smart Contracts (✅)"]
    end

    subgraph Phase2["Phase 2: Modern Weaknesses - Tier 2 CWEs (✅ Complete)"]
        P2A["Subphase 2.1: SSRF & Network Sinks - CWE-918 (✅)"]
        P2B["Subphase 2.2: Cryptography & Secrets - CWE-327, 798 (✅)"]
        P2C["Subphase 2.3: Concurrency & TOCTOU - CWE-362, 367 (✅)"]
        P2D["Subphase 2.4: XML & Deserialization - CWE-611, 502 (✅)"]
    end

    subgraph Phase3["Phase 3: Control-Flow Depth & Sanitizers"]
        P3A["Subphase 3.1: Async/Await & Event-Driven Flows"]
        P3B["Subphase 3.2: Closures, Callbacks & Higher-Order Functions"]
        P3C["Subphase 3.3: Incomplete/Bypassable Sanitizer Matrix"]
    end

    subgraph Phase4["Phase 4: Frontier Domains & Distributed Flows"]
        P4A["Subphase 4.1: OWASP LLM / AI Security Corpus"]
        P4B["Subphase 4.2: Polyglot Distributed Microservice Taint Flows"]
    end

    subgraph Phase5["Phase 5: Low-Level Assembly & Binary SAST"]
        P5A["Subphase 5.1: x86_64 Assembly (AT&T / Intel)"]
        P5B["Subphase 5.2: ARM64 / AArch64 Assembly"]
        P5C["Subphase 5.3: WebAssembly (WASM / WAT)"]
    end

    Phase1 --> Phase2
    Phase2 --> Phase3
    Phase3 --> Phase4
    Phase4 --> Phase5
```

---

## 4. Work Breakdown Structure (Parallelizable Subphases & Tasks)

Every task is an atomic unit of work that can be executed independently (via subagents) following the Spec Kit protocol:
1. Sample authoring (`corpus/<lang>/cwe-XXX-...`)
2. Deterministic gold generation (`python tools/generate_gold.py --language <lang>`)
3. Test suite updates (`tests/test_gold_consistency.py`)
4. Dashboard integration (`tools/generate_dashboard.py`)

---

### Phase 1: High-Value Ecosystem Expansion (Parallelizable across languages)

#### Subphase 1.1: TypeScript / Modern Runtime (`corpus/typescript/`)
* **Discipline Axis**: Strict Type Boundaries vs `any` escapes & DOM/Node runtime sinks.
* **Tasks**:
  - `TS-001`: Update `tools/generate_gold.py` to register `typescript` (.ts) file extensions and comment delimiters.
  - `TS-002`: Author Core CWE Top 25 samples in `corpus/typescript/` (Tainted input -> typed transforms -> dangerous sinks).
  - `TS-003`: Author TypeScript depth samples (`inter_func` and `cross_file`).
  - `TS-004`: Author TypeScript discipline suite (type-safe validation guards vs unvalidated assertions).
  - `TS-005`: Add `tests/contract/test_typescript_corpus.py` and pin in `test_gold_files_unchanged.py`.

#### Subphase 1.2: PHP 8.x Modern Ecosystem (`corpus/php/`)
* **Discipline Axis**: Parameterized PDO & Safe Type Coercion vs Global Superglobals (`$_GET`, `$_POST`, `$_REQUEST`).
* **Tasks**:
  - `PHP-001`: Update `tools/generate_gold.py` for PHP syntax and docblock annotations.
  - `PHP-002`: Author Core CWE Top 25 samples (SQLi, Command Injection, Phar Deserialization CWE-502, Dynamic Code Exec CWE-094).
  - `PHP-003`: Author PHP inter-procedural and cross-file depth samples.
  - `PHP-004`: Author PHP discipline suite (raw `eval`/`system` vs wrapped safe helpers).
  - `PHP-005`: Add `tests/contract/test_php_corpus.py` and test pins.

#### Subphase 1.3: Solidity & Smart Contract Security (`corpus/solidity/`)
* **Discipline Axis**: Checks-Effects-Interactions & SafeMath vs Unchecked State Mutations.
* **Tasks**:
  - `SOL-001`: Define Solidity taxonomy mapping in `corpus/TAXONOMY_SMART_CONTRACTS.md` (Reentrancy SWC-107/CWE-841, Unchecked Call SWC-104/CWE-252, Arithmetic Over/Underflow CWE-190).
  - `SOL-002`: Author 12 high-priority smart contract vulnerability samples in `corpus/solidity/`.
  - `SOL-003`: Author safe discipline counterparts (OpenZeppelin ReentrancyGuard, SafeERC20).
  - `SOL-004`: Add contract tests in `tests/contract/test_solidity_corpus.py`.

---

### Phase 2: Modern Weakness Additions (Tier 2 CWEs) (✅ Complete - 2026-10-27)

#### Subphase 2.1: Server-Side Request Forgery & Network Sinks (CWE-918) (✅ Complete)
* **Tasks**:
  - `CWE918-001`: Add CWE-918 to `corpus/TAXONOMY.md` with ATT&CK T1190 mapping. (✅)
  - `CWE918-002`: Author CWE-918 positive & negative samples across Python, Go, Java, JavaScript, and C#. (✅)
  - `CWE918-003`: Author depth & cross-file SSRF samples (URL builder / HTTP client separation). (✅)
  - `CWE918-004`: Author defensive discipline samples (URL parsing, allowlist validation, DNS pinning). (✅)

#### Subphase 2.2: Cryptographic Primitives & Hardcoded Secrets (CWE-327, CWE-328, CWE-338, CWE-347, CWE-798) (✅ Complete)
* **Tasks**:
  - `CRYPTO-001`: Add CWE-327, CWE-328, CWE-338, CWE-347, and CWE-798 to taxonomy. (✅)
  - `CRYPTO-002`: Author crypto and secrets suites across Python, Go, JavaScript, Java, and C# (36 sample files, 19 gold findings). (✅)
  - `CRYPTO-003`: Author discipline suites (secure CSPRNG vs deterministic PRNG, KMS/Env secrets vs literal strings). (✅)
  - `CRYPTO-004`: Author interprocedural and cross-file depth flow paths with SARIF `codeFlows`. (✅)

#### Subphase 2.3: Concurrency, Race Conditions & TOCTOU (CWE-362, CWE-367) (✅ Complete)
* **Tasks**:
  - `RACE-001`: Define TOCTOU file access and multithreaded shared-state race condition taxonomy. (✅)
  - `RACE-002`: Author CWE-362/367 samples in Go (goroutines), Java (concurrent threads), C/C++ (pthreads/mutexes), and Python (asyncio/file locks) — 22 files, 10 gold findings. (✅)
  - `RACE-003`: Author synchronized/mutex-guarded safe counterparts and depth flow paths (`codeFlows`). (✅)
  - `RACE-004`: Contract verification in `tests/contract/test_concurrency_toctou_corpus.py` and documentation in `docs/CONCURRENCY_TOCTOU_SUITE.md`. (✅)

#### Subphase 2.4: XML External Entities & Unsafe Deserialization (CWE-611, CWE-776, CWE-502) (✅ Complete)
* **Tasks**:
  - `XXE-001`: Define XXE, entity expansion (Billion Laughs), and unsafe deserialization taxonomy and technique mappings. (✅)
  - `XXE-002`: Author CWE-611, CWE-776, and CWE-502 samples across Python, Java, C#, and PHP — 26 files, 11 gold findings. (✅)
  - `XXE-003`: Author safe parser configuration, defusedxml, prohibit DTD, and JSON/HMAC defensive counterparts. (✅)
  - `XXE-004`: Contract verification in `tests/contract/test_xxe_deserialization_corpus.py` and documentation in `docs/XXE_DESERIALIZATION_SUITE.md`. (✅)

---

### Phase 3: Control-Flow Depth & Advanced Sanitizer Matrices

#### Subphase 3.1: Asynchronous & Reactive Dataflow Matrices
* **Tasks**:
  - `ASYNC-001`: Design asynchronous taint-tracking taxonomy in `specs/017-async-flow-depth/spec.md`.
  - `ASYNC-002`: Author Python asyncio (async/await, `asyncio.gather`, task queues) depth samples.
  - `ASYNC-003`: Author JavaScript/TypeScript Promise/async pipeline depth samples.
  - `ASYNC-004`: Author Go goroutine + channel propagation depth samples.
  - `ASYNC-005`: Author C# async/await `Task<T>` and LINQ query flow depth samples.

#### Subphase 3.2: Flawed vs Flawless Sanitizer Bypass Matrix (SANBYPASS-001/002 ✅ Complete; 003 open)
* **Tasks**:
  - `SANBYPASS-001`: Define subtle sanitizer flaws (e.g. single-pass `.replace("../", "")`, unanchored regex `^https://example.com`, incomplete blacklist). (✅ CWE-022, CWE-601, CWE-079 in `corpus/TAXONOMY.md`)
  - `SANBYPASS-002`: Author paired bypass vs robust sanitizer samples across Python, JS, Java, and Go. (✅ `corpus/sanitizer-bypass/` — 30 files, 15 gold findings; see `docs/SANITIZER_BYPASS_SUITE.md`)
  - `SANBYPASS-003`: Benchmark SAST tools to identify scanners that grant false negative passes to broken sanitizers. (open)

---

### Phase 4: Modern AI Threat Models & Distributed Polyglot Flows

#### Subphase 4.1: OWASP LLM / AI Application Security (`corpus/llm-python/`, `corpus/llm-typescript/`)
* **Tasks**:
  - `LLM-001`: Define OWASP LLM Top 10 taxonomy (Prompt Injection CWE-1426, Insecure Output Handling CWE-1427, Vector DB Poisoning).
  - `LLM-002`: Author Python LangChain/LlamaIndex/Raw API samples showing untrusted user input flowing into system prompts and SQL/Shell sinks.
  - `LLM-003`: Author TypeScript AI Agent samples showing unvalidated LLM tool-calling actions.
  - `LLM-004`: Author negative/guardrail samples (structured output schemas, NeMo Guardrails, input/output validation).

#### Subphase 4.2: Polyglot Distributed Microservice Taint Flows
* **Tasks**:
  - `POLY-001`: Design multi-service corpus schema (`corpus/distributed-order-service/`) connecting Go Gin frontend to Python FastAPI worker over gRPC/JSON.
  - `POLY-002`: Author distributed source-to-sink vulnerability paths.
  - `POLY-003`: Extend `tools/score_codeflows.py` to evaluate multi-file, cross-service SARIF thread flows.

---

### Phase 5: Low-Level Assembly & Binary SAST Suites

#### Subphase 5.1: x86_64 Assembly (`corpus/x86_64-asm/`)
* **Discipline Axis**: Stack Frame & Register Integrity vs ROP Gadget / Buffer Overruns (AT&T & Intel syntax).
* **Tasks**:
  - `ASM64-001`: Register `.s` / `.asm` comment syntax (`# GOLD:`, `; GOLD:`) in `tools/generate_gold.py`.
  - `ASM64-002`: Author stack-based overflow (CWE-121 / CWE-787), unchecked syscall args (CWE-078 / CWE-088), and format string register clobbering in x86_64.
  - `ASM64-003`: Author stack canary guard (`__stack_chk_fail`) and shadow call stack safe discipline counterparts.
  - `ASM64-004`: Add contract tests in `tests/contract/test_x86_64_asm_corpus.py`.

#### Subphase 5.2: ARM64 / AArch64 Assembly (`corpus/arm64-asm/`)
* **Discipline Axis**: Pointer Authentication (PAC) & Branch Target Identification (BTI) vs Link Register (X30) Overwriting.
* **Tasks**:
  - `ARM64-001`: Author ARM64 stack corruption, unaligned SIMD/NEON memory access, and unchecked SVC syscall argument samples.
  - `ARM64-002`: Author safe discipline suites: `PACIASP` / `AUTIASP` authenticated returns and `BTI c` instruction landing pads.
  - `ARM64-003`: Add contract tests in `tests/contract/test_arm64_asm_corpus.py`.

#### Subphase 5.3: WebAssembly Text Format (`corpus/wasm/`)
* **Discipline Axis**: Linear Memory Bounds & Indirect Table Safety vs Sandboxing Escapes.
* **Tasks**:
  - `WASM-001`: Register `.wat` syntax in `tools/generate_gold.py`.
  - `WASM-002`: Author linear memory out-of-bounds (CWE-119 / CWE-125), `call_indirect` table index hijacking, and dangerous host import samples.
  - `WASM-003`: Author memory-bounded assertion guards (`memory.size` check) and validated table dispatchers.
  - `WASM-004`: Add contract tests in `tests/contract/test_wasm_corpus.py`.

#### Subphase 5.4: Binary & Decompiler Output Adapters
* **Tasks**:
  - `BIN-001`: Implement `tools/adapt_binary_sast.py` converting Ghidra, angr, and Binary Ninja alert exports into standard SARIF v2.1.0.
  - `BIN-002`: Add contract test `tests/unit/test_adapt_binary_sast.py`.

---

## 5. Execution Strategy: Token-Budget & Parallel Agent Allocation

### Parallel Workstream Matrix
Because corpus languages and independent CWE additions have **zero cross-dependencies**, they can be dispatched concurrently to independent subagents:

```
┌────────────────────────────────────────────────────────┐
│               Concurrent Workstreams                   │
├────────────────────┬──────────────────┬────────────────┤
│    Agent Stream A  │   Agent Stream B │  Agent Stream C│
├────────────────────┼──────────────────┼────────────────┤
│ Subphase 1.1 (TS)  │ Subphase 1.2(PHP)│ Subphase 1.3   │
│                    │                  │ (Solidity)     │
├────────────────────┼──────────────────┼────────────────┤
│ Subphase 2.1(SSRF) │ Subphase 2.2     │ Subphase 2.3   │
│                    │ (Crypto/Secrets) │ (Concurrency)  │
├────────────────────┼──────────────────┼────────────────┤
│ Subphase 3.1(Async)│ Subphase 3.2     │ Subphase 4.1   │
│                    │ (Sanitizer Traps)│ (LLM Security) │
├────────────────────┼──────────────────┼────────────────┤
│ Subphase 5.1       │ Subphase 5.2     │ Subphase 5.3   │
│ (x86_64 Asm)       │ (ARM64 Asm)      │ (WASM / WAT)   │
└────────────────────┴──────────────────┴────────────────┘
```

### Model Selection per Subagent (Gemini Guidelines)
* **Corpus Authoring & Template Expansion**: Default to `flash` / `flash_lite` for mechanical sample creation, gold generation, and fixture formatting.
* **Taxonomy & Complex Flow Design**: Use `inherit` or `pro` for architecting nuanced AST/flow rules and distributed cross-service contracts.
