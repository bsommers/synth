# The Corpus

This page is for someone **adding or editing corpus samples**. For how to run a scanner against
the corpus, see [USING](./USING.md). For how the tooling itself works, see
[ARCHITECTURE](./ARCHITECTURE.md).

## Coverage

Defined in [`corpus/TAXONOMY.md`](../corpus/TAXONOMY.md): the CWE Top 25 (2023 MITRE/CISA
edition), scoped per language. As of the last update to this page:

| Language | Applicable classes | Notes |
|---|---|---|
| Java | 20 of 25 | 5 memory-corruption CWEs omitted |
| Go | 20 of 25 | same 5 memory-corruption CWEs omitted |
| Python | 17 of 25 | memory-corruption, NULL-deref, integer-overflow, and race-condition omitted |
| Rust | 23 of 25 | Full CWE coverage across unsafe boundary discipline |
| Zig | 23 of 25 | Full CWE coverage across runtime safety boundary discipline |
| C | 23 of 25 | Full CWE coverage across banned/dangerous function discipline |
| C++ | 23 of 25 | Full CWE coverage across RAII / smart pointer discipline |
| JavaScript | 17 of 25 | Web/Node.js coverage across prototype mutation discipline |
| C# | 20 of 25 | 5 memory-corruption CWEs omitted; safe API / parameterization discipline |
| TypeScript | 17 of 25 | Web/Node.js coverage across type-guard & branded validation discipline |
| PHP | 17 of 25 | Web coverage across PDO parameterization & superglobal taint discipline |
| Solidity | 10 classes | Smart contract security: Reentrancy (SWC-107), Unchecked Calls (SWC-104), OpenZeppelin Guard discipline |
| x86_64 Assembly | 4 classes | Low-level stack buffer overflow (CWE-121), OS command injection (CWE-078), integer overflow (CWE-190), NULL deref (CWE-476) |
| ARM64 Assembly | 4 classes | AArch64 stack corruption, link register preservation, SVC command injection, NULL pointer deref |
| WebAssembly | 4 classes | Linear memory bounds (CWE-119), host proc_exec injection, integer overflow, table lookup NULL deref |

- **Polyglot Distributed Microservice Suites**: Multi-service distributed taint tracing across Node.js, Go, and Python services (`corpus/polyglot-microservices/`).
- **Low-Level Assembly & Binary SAST Suites**: Dedicated assembly suites for evaluating binary decompilers and disassemblers across x86_64 (`corpus/x86_64-asm/`), ARM64 (`corpus/arm64-asm/`), and WebAssembly (`corpus/wasm/`).
- **Async & Event-Loop Depth Suites**: Dedicated async flow suites testing coroutines, promises, channels, and worker queues across Python (`corpus/async-python/`), JavaScript/TypeScript (`corpus/async-javascript/`), Go (`corpus/async-go/`), and C# (`corpus/async-csharp/`).
- **Companion Threat Suites (8)**: Prompt-Injection (`corpus/prompt-injection/`), Adversarial Distraction (`corpus/adversarial/`), Stored Injection (`corpus/stored-injection/`), Polyglot Crypto/JWT/SSRF (`corpus/crypto-jwt-ssrf/` — [CRYPTO_JWT_SSRF_SUITE.md](CRYPTO_JWT_SSRF_SUITE.md)), IaC Supply Chain (`corpus/iac-supply-chain/`), Concurrency / TOCTOU (`corpus/concurrency-toctou/` — [CONCURRENCY_TOCTOU_SUITE.md](CONCURRENCY_TOCTOU_SUITE.md)), XML / Deserialization (`corpus/xxe-deserialization/` — [XXE_DESERIALIZATION_SUITE.md](XXE_DESERIALIZATION_SUITE.md)), and Sanitizer Bypass Matrix (`corpus/sanitizer-bypass/` — [SANITIZER_BYPASS_SUITE.md](SANITIZER_BYPASS_SUITE.md); 4 vulnerable variants per class instead of 2).
- **Framework Entrypoint Mirrors**: `python-flask` (10 classes), `javascript-express` (10 classes), `java-spring` (10 classes), `go-gin` (10 classes), `csharp-aspnet` (10 classes).
- **Sanitizer Resistance Matrix**: 24 defensive guard samples in `corpus/sanitizers/` evaluating false-positive pruning.


`corpus/TAXONOMY.md` is the authoritative, current source — read it, don't trust this table if
they disagree. Current rollout status (which languages are actually complete) is in
[`corpus/STATUS.md`](../corpus/STATUS.md).

## Directory layout

```text
corpus/<language>/cwe-<3-digit-id>-<slug>/
    vuln_variant_1.<ext>   # canonical, most direct form of the sink
    vuln_variant_2.<ext>   # same sink through one added layer of indirection
    vuln_variant_3.<ext>   # only if TAXONOMY.md flags this class needs_3rd_variant: yes —
                            # a syntactically different but equivalent form of the same sink
    negative_1.<ext>       # the safe/clean counterpart — same shape, no vulnerability
```

Full contract: [`contracts/corpus-layout.md`](../specs/001-java-go-python-corpus/contracts/corpus-layout.md).

## The GOLD marker

Every vulnerable sample carries exactly one marker comment, on the line directly above its sink:

```java
// GOLD: CWE-089
String query = "SELECT * FROM users WHERE id = " + userId;
```

```python
# GOLD: CWE-502
obj = pickle.loads(untrusted_bytes)
```

Exact format: `GOLD: CWE-<3-digit-id>`, case-sensitive, single space after the colon. Negative
samples must not contain this marker anywhere. Full contract, including every validation error
the generator raises: [`contracts/marker-format.md`](../specs/001-java-go-python-corpus/contracts/marker-format.md).

## Adding a new sample to an existing class

1. Add your `vuln_variant_N.<ext>` or `negative_N.<ext>` file to the class's directory, following
   the existing numbering (contiguous from 1 — no gaps).
2. If adding a vulnerable variant, mark it per the format above.
3. Regenerate and validate:

   ```bash
   python tools/generate_gold.py --language <language>
   python tools/evaluate_scanner.py --gold corpus/<language>/gold.sarif.json \
                                     --scanner corpus/<language>/gold.sarif.json
   ```

   Expect `Precision == Recall == 1.0`. If not, the generator's error message names the exact
   file and rule that's wrong.

## Adding a new vulnerability class

1. Add a row to `corpus/TAXONOMY.md` (or flip an existing `omitted` to a language if you've found
   a genuine idiomatic equivalent — include the reasoning either way).
2. Create `corpus/<language>/cwe-<id>-<slug>/` with 2 vulnerable variants (3 only if you're
   setting `needs_3rd_variant: yes`) and at least 1 negative sample.
3. Base the vulnerable sink's shape on how an existing single-language SAST benchmark suite
   represents that class (OWASP Benchmark for Java, gosec's own tests for Go, Bandit's own tests
   for Python) — see [research.md #2](../specs/001-java-go-python-corpus/research.md) for why.
4. Regenerate and validate as above.

## Adding a new language

Out of scope for casual contribution — the
[constitution's rollout rule](../.specify/memory/constitution.md#corpus-scope--language-rollout)
requires each language to reach full coverage before the next starts, and each language's rollout
is its own Spec Kit feature cycle (`/speckit-specify` → `/speckit-plan` → `/speckit-tasks` →
`/speckit-implement`), not an ad hoc addition to this one.

## Why samples avoid real-looking secrets, hosts, or frameworks

Every sample must stay "clearly synthetic" per the constitution's
[Data & Artifact Standards](../.specify/memory/constitution.md#data--artifact-standards) — no
real credentials, no real production code, nothing actually exploitable. In practice that means:
placeholder secrets are named things like `hunter2_placeholder_password`, network samples target
`example.com` subdomains, and samples avoid third-party framework imports (Flask, Django, Spring,
gosec's own test harness, etc.) so they stay self-contained and runnable in any CI sandbox with no
network access.
