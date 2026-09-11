# Feature Specification: Advanced Vulnerability & Taint Dimensions

**Feature Branch**: `specs/020-advanced-taint-dimensions`  
**Created**: 2026-09-11  
**Status**: Draft  
**Input**: User description: "Advanced Vulnerability / Taint Dimensions"

---

## Executive Summary

Feature 020 expands the Synth synthetic benchmark suite into **Advanced Vulnerability and Taint Dimensions**, addressing critical blind spots in modern Static Application Security Testing (SAST) engines:
1. **Distributed & Polyglot Cross-Service Taint**: Tracking dataflow across service boundaries (HTTP/REST, gRPC/Protobuf, Message Queues/Event Buses) spanning multiple language runtimes.
2. **AI / LLM-Prompt Taint & Tool Invocations**: Tracing untrusted external data into LLM prompt templates (Indirect Prompt Injection, CWE-1426) and unvalidated model output execution into sensitive execution sinks (Insecure Output Handling, CWE-1427).
3. **Subtle Sanitizer Flaw & Bypass Matrix**: Distinguishing between flawed sanitizers (single-pass strip, unanchored regex, type juggling) and robust sanitizers.
4. **Modern Network & Concurrency Sinks**: Evaluating SSRF (CWE-918), Race Conditions / TOCTOU (CWE-362 / CWE-367), and Broken Cryptography (CWE-327 / CWE-798).

---

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Distributed & Polyglot Cross-Boundary Taint Tracking (Priority: P1)

As a security architect or benchmark evaluator,  
I want to evaluate whether SAST scanners can trace untrusted input across microservice network boundaries (e.g., Go API gateway to Python backend worker via gRPC/REST),  
So that I can identify tools capable of end-to-end distributed taint tracking without losing flow context at RPC boundaries.

**Why this priority**: Modern cloud applications are decomposed into polyglot microservices; scanner blind spots at network/RPC boundaries represent the largest source of false negatives in enterprise SAST.

**Independent Test**: Can be tested by evaluating scanner SARIF outputs against the multi-service corpus (`corpus/distributed-flows/`) and measuring cross-service Recall ($R_{\text{dist}}$) and CodeFlow step continuity.

**Acceptance Scenarios**:
1. **Given** a multi-service test case where tainted input originates in a Go frontend and sinks into a Python SQL query via gRPC, **When** the evaluation tool runs against the gold SARIF, **Then** the scanner is credited with a True Positive if and only if both the source-service sink and target-service vulnerability are matched.
2. **Given** a distributed flow where intermediate RPC payload sanitization or schema validation occurs, **When** the scanner analyzes the service graph, **Then** it accurately recognizes the sanitized boundary without reporting a false positive.

---

### User Story 2 - AI / LLM Indirect Prompt Injection & Tool-Sink Taint (Priority: P2)

As an AppSec engineer securing Generative AI applications,  
I want benchmark samples that evaluate dataflow from untrusted external sources (user messages, fetched web pages, RAG document stores) into LLM system prompts and subsequent dangerous tool-execution sinks,  
So that I can objectively measure SAST scanner accuracy on OWASP Top 10 for LLM Applications (CWE-1426, CWE-1427).

**Why this priority**: LLM agents connecting to tools (SQL databases, bash executors, webhooks) introduce novel taint pathways where unvalidated model outputs act as untrusted proxy inputs to high-severity sinks.

**Independent Test**: Can be tested independently by running `tools/evaluate_scanner.py` on the LLM corpus (`corpus/llm/`) with deterministic gold SARIF files.

**Acceptance Scenarios**:
1. **Given** a Python/TypeScript AI agent sample where untrusted user input is interpolated into an LLM prompt that triggers an unvalidated tool call to a shell execution sink, **When** evaluated against gold standard SARIF, **Then** the vulnerability is scored as a true positive for CWE-1426/CWE-1427.
2. **Given** an AI agent sample that validates tool arguments against strict schema constraints or uses structured output guarantees before executing sinks, **When** evaluated, **Then** scanners flagging the safe path are marked as False Positives.

---

### User Story 3 - Incomplete & Bypassable Sanitizer Benchmark Matrix (Priority: P3)

As a vulnerability researcher,  
I want paired benchmark samples comparing flawed sanitizers (e.g., single-pass string replacement, unanchored regex match) against robust sanitizers across major languages,  
So that I can detect scanners that naively clear taint upon seeing any sanitization method call without analyzing transformation semantics.

**Why this priority**: Naive taint engines frequently clear taint upon recognizing functions named `sanitize`, `clean`, or `replace`, creating critical false negative blind spots for exploit bypasses.

**Independent Test**: Can be independently tested via `tools/evaluate_sanitizers.py` to calculate the Sanitizer Bypass Discrimination Score ($S_{\text{disc}}$).

**Acceptance Scenarios**:
1. **Given** a vulnerable sample using `str.replace("../", "")` (vulnerable to `..././`), **When** evaluated, **Then** ground truth marks it as a True Positive vulnerability.
2. **Given** a secure counterpart using canonical path normalization and allowlist prefix checking, **When** evaluated, **Then** ground truth marks it as safe (negative).

---

### User Story 4 - Modern Network & Concurrency Sinks (Priority: P4)

As a benchmark user,  
I want ground-truth test cases covering Server-Side Request Forgery (CWE-918) and Time-of-Check to Time-of-Use / Race Conditions (CWE-362/CWE-367),  
So that coverage extends to modern high-impact attack vectors beyond basic SQLi and XSS.

**Why this priority**: SSRF and TOCTOU weaknesses are high-severity vulnerabilities in cloud-native and concurrent systems.

**Independent Test**: Evaluated via existing `evaluate_scanner.py` and taxonomy mapping tools across all supported languages.

**Acceptance Scenarios**:
1. **Given** unvalidated user input flowing into HTTP client request URIs (CWE-918), **When** evaluated against gold SARIF, **Then** positive and negative cases are properly scored with MITRE ATT&CK T1190 mapping.
2. **Given** asynchronous file check followed by separate file modification without atomic locking (CWE-367), **When** evaluated, **Then** the vulnerability is correctly flagged with appropriate concurrency sink locations.

---

## Edge Cases

- **Cross-Service File Referencing in SARIF**: How does the evaluation harness handle relative URIs in SARIF when findings span multiple distinct service subdirectories?
- **Ambiguous Tool-Calling Flows**: Handling AI agent frameworks where LLM output is parsed into structured objects before passing to sink functions.
- **Polyglot Type Transformations**: Handling protocol buffer or JSON serialization/deserialization where type shapes change across languages.
- **Complex Regex Sanitizers**: Ensuring gold standards provide exact characterization of regex bypass conditions.

---

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide synthetic test cases for distributed polyglot microservice flows covering HTTP/REST and gRPC communication across Python, Go, and TypeScript.
- **FR-002**: System MUST generate deterministic gold-standard SARIF v2.1.0 representations for distributed multi-service finding locations and code flow steps.
- **FR-003**: System MUST provide synthetic benchmark samples for OWASP LLM Top 10 vulnerabilities, specifically Prompt Injection (CWE-1426) and Insecure Output Handling / Tool Execution (CWE-1427).
- **FR-004**: System MUST include defensive discipline and guardrail implementations (e.g., structured output schemas, allowlists) for all AI/LLM samples.
- **FR-005**: System MUST provide a comprehensive Sanitizer Bypass Matrix contrasting flawed sanitization (single-pass replace, naive regex, blacklists) with secure sanitization across supported languages.
- **FR-006**: System MUST add test cases for SSRF (CWE-918) and Concurrency/TOCTOU (CWE-362, CWE-367) with MITRE ATT&CK mappings.
- **FR-007**: System MUST validate all new corpus files and gold SARIF files using self-consistency contract tests and zero external runtime dependencies.
- **FR-008**: CLI evaluation tools (`evaluate_scanner.py`, `score_codeflows.py`, `generate_dashboard.py`) MUST support scoring distributed flows and new vulnerability taxonomy mappings.

### Key Entities

- **DistributedFlowCase**: A paired multi-service test case comprising a client/producer service, a transmission contract (Protobuf/OpenAPI), and a server/consumer service containing the final sink.
- **LLMTaintFlow**: A dataflow path starting from untrusted external context, transitioning through prompt construction, model execution, and terminating in a high-privilege tool or OS sink.
- **SanitizerBypassPair**: A test case pair contrasting an incomplete/bypassable sanitizer transformation with a semantically sound sanitizer.
- **GoldSARIFFinding**: A standardized SARIF result recording the target CWE, physical location, logical location, rule metadata, and full `codeFlows` execution steps.

---

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of new synthetic samples adhere to the zero-external-dependencies invariant for tooling and validate against SARIF v2.1.0 specification.
- **SC-002**: Complete test suite passes with 0 failures across all existing and new contract tests.
- **SC-003**: Automated gold generation (`python tools/generate_gold.py`) deterministically reproduces 100% of gold findings across all new test suites.
- **SC-004**: The interactive benchmark dashboard (`tools/generate_dashboard.py`) successfully visualizes distributed flows, LLM security metrics, and sanitizer bypass discrimination scores.

---

## Assumptions

- Microservice distributed flows can be represented in synthetic multi-directory structures with relative file paths that conform to SARIF v2.1.0.
- Standard Python 3 standard library remains sufficient for all gold generation, parsing, and scoring logic without introducing external package dependencies.
- Scanners under test may emit findings referencing either the client invocation point, the server sink point, or the full end-to-end codeFlow path.
