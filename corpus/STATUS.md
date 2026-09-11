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
solidity: complete (2026-09-10)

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
solidity: depth complete (2026-09-10)

<!-- framework-mirror rollout (specs/010-framework-mirrors) -->

python-flask: complete (2026-09-09)
javascript-express: complete (2026-09-09)
java-spring: complete (2026-09-09)
go-gin: complete (2026-09-09)

<!-- csharp-aspnet mirror (specs/014-aspnet-mirror) -->

csharp-aspnet: complete (2026-09-10)

<!-- async & event-loop depth suites (specs/019-async-event-loop-depth) -->

async-python: complete (2026-09-11)
async-javascript: complete (2026-09-11)
async-go: complete (2026-09-11)
async-csharp: complete (2026-09-11)

<!-- companion threat & adversarial suites -->

prompt-injection: complete (2026-09-11)
adversarial: complete (2026-09-11)
stored-injection: complete (2026-09-11)
crypto-jwt-ssrf: complete (2026-09-11)
iac-supply-chain: complete (2026-09-11)

<!-- low-level assembly & binary sast suites (Phase 5) -->

x86_64-asm: complete (2026-09-11)
arm64-asm: complete (2026-09-11)
wasm: complete (2026-09-11)

<!-- polyglot distributed microservice suites (Phase 4.2) -->

polyglot-microservices: complete (2026-09-11)


