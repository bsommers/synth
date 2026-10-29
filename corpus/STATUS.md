# Corpus Rollout Status

Append-only log. One line per language, added by that language's rollout checkpoint task
(T032/T055/T075) the first time its self-consistency test passes and quickstart.md steps 1-5
succeed. Never edit or remove an existing line — this is the durable completion record SC-003
refers to (see data-model.md "Completion record").

<!-- entries appended below, oldest first -->

java: complete (2026-09-03)
go: complete (2026-09-03)
python: complete (2026-09-03)
rust: complete (2026-09-05)
zig: complete (2026-09-05)
c: complete (2026-09-06)
cpp: complete (2026-09-08)
javascript: complete (2026-09-08)
csharp: complete (2026-09-09)
typescript: complete (2026-09-10)
php: complete (2026-09-10)
solidity: complete (2026-09-10) — 10 smart contract classes (arbitrary external call classified under CWE-829 / SWC-112)

<!-- depth-sample rollout (specs/005-interprocedural-depth), tracked separately from language
     completion above: a language is "complete" once its classes are covered, and gains depth
     coverage later, one language at a time. -->

python: depth complete (2026-09-06)
java: depth complete (2026-09-07)
go: depth complete (2026-09-07)
rust: depth complete (2026-09-07)
zig: depth complete (2026-09-07)
c: depth complete (2026-09-07)
cpp: depth complete (2026-09-08)
javascript: depth complete (2026-09-08)
csharp: depth complete (2026-09-09)
typescript: depth complete (2026-09-10)
php: depth complete (2026-09-10)
solidity: depth complete (2026-09-10) — inter-procedural & cross-file smart contract depth (CWE-829 / SWC-112)

<!-- framework-mirror rollout (specs/010-framework-mirrors) -->

python-flask: complete (2026-09-09)
javascript-express: complete (2026-09-09)
java-spring: complete (2026-09-09)
go-gin: complete (2026-09-09)

<!-- csharp-aspnet mirror (specs/014-aspnet-mirror) -->

csharp-aspnet: complete (2026-09-10)

<!-- async & event-loop depth suites (specs/019-async-event-loop-depth) -->

async-python: complete (2026-09-11) — Python asyncio event-loop taint suite (4 classes, 35 gold findings, 59 files)
async-javascript: complete (2026-09-11) — JavaScript/Node Promise & event-loop suite (4 classes, 35 gold findings, 59 files)
async-go: complete (2026-09-11) — Go goroutine channel/concurrency suite (4 classes, 35 gold findings, 59 files)
async-csharp: complete (2026-09-11) — C# async/await Task concurrency suite (4 classes, 35 gold findings, 59 files)

<!-- companion threat & adversarial suites -->

prompt-injection: complete (2026-09-11) — Python pilot threat suite (N=9 samples [6 positive, 3 negative], 6 gold findings, single-language prototype)
adversarial: complete (2026-09-11) — Python adversarial evade-and-obfuscate suite (N=9 samples [6 positive, 3 negative], 6 gold findings, single-language prototype)
stored-injection: complete (2026-09-11) — Python/JavaScript multi-stage persistence suite (N=14 samples [6 positive, 8 negative/crossfile], 6 gold findings)
crypto-jwt-ssrf: complete (2026-09-11) — Python JWT SSRF cryptographic suite (N=9 samples [6 positive, 3 negative], 6 gold findings, single-language prototype)
iac-supply-chain: complete (2026-09-11) — Multi-format IaC suite [Terraform/K8s/GitHub Actions/Dockerfile] (N=8 samples [6 positive, 2 negative], 6 gold findings)

<!-- low-level assembly & binary sast suites (Phase 5) -->

x86_64-asm: complete (2026-09-11) — x86_64 Assembly binary SAST suite (16 files, 10 gold findings)
arm64-asm: complete (2026-09-11) — ARM64 Assembly binary SAST suite (14 files, 9 gold findings)
wasm: complete (2026-09-11) — WebAssembly WAT binary SAST suite (14 files, 9 gold findings)

<!-- polyglot distributed microservice suites (Phase 4.2) -->

polyglot-microservices: complete (2026-09-11) — Multi-service polyglot architecture [Python/Go/Node/Java] (N=12 files, 7 gold findings)

<!-- Tier 2 Modern Weaknesses Expansion (Phase 2) -->

crypto-jwt-ssrf: Phase 2 expansion complete (2026-10-27) — Polyglot & depth expansion across Python/Go/JS/Java/C# (6 classes [CWE-327, CWE-328, CWE-338, CWE-347, CWE-798, CWE-918], 36 sample files, 19 gold findings, 7 depth findings with codeFlows)
concurrency-toctou: complete (2026-10-27) — Concurrency, race conditions & TOCTOU companion suite [Python/C/C++/Go/Java] (3 classes [cwe-367-toctou-filesystem, cwe-362-shared-state-race, cwe-362-async-task-race], 22 sample files, 10 gold findings, 4 depth findings with codeFlows)
xxe-deserialization: complete (2026-10-27) — XML external entity & deserialization companion suite [Python/Java/C#/PHP] (3 classes [cwe-611-xxe-injection, cwe-776-xml-entity-expansion, cwe-502-unsafe-deserialization], 26 sample files, 11 gold findings, 5 depth findings with codeFlows)

<!-- Flawed vs Flawless Sanitizer Bypass Matrix (Phase 3.2) -->

sanitizer-bypass: complete (2026-10-28) — Flawed-vs-flawless sanitizer bypass matrix [Python/JavaScript/Java/Go] (3 classes [cwe-022-single-pass-path-strip, cwe-601-unanchored-redirect-regex, cwe-079-incomplete-xss-blacklist], 30 sample files, 15 gold findings, 3 depth findings with codeFlows; 4 vulnerable variants + 4 negatives per class)
