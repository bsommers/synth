# Feature Specification: Framework-Annotated Corpus Mirrors

**Feature Branch**: `specs/010-framework-mirrors`  
**Status**: In Progress  
**Category**: Corpus & Framework Modeling  

---

## 1. Executive Summary

Traditional SAST benchmarks often present code as isolated, standalone functions taking parameter arguments (e.g. `def process(user_input): ...`). However, modern enterprise taint-analysis engines (such as GitHub CodeQL, Snyk, Semgrep Pro, SonarQube) rely heavily on framework-specific models to identify sources of untrusted data (`RemoteFlowSource`). When benchmarked on raw functions, such tools often score artificially low because their taint tracking rules require framework entrypoint annotations (e.g. Flask `@app.route`, Spring `@GetMapping`, Express `app.get`, Gin `c.Query`).

Feature 010 introduces **Framework-Annotated Corpus Mirrors** for four primary web ecosystems:
1. `corpus/python-flask/` (Python Flask)
2. `corpus/javascript-express/` (JavaScript Express)
3. `corpus/java-spring/` (Java Spring Boot)
4. `corpus/go-gin/` (Go Gin)

These mirrors wrap flow-bearing and web-relevant CWE Top 25 weaknesses in real framework decorators, handler signatures, and request parameter extractors, enabling apples-to-apples evaluation of enterprise SAST rules in their native operating configurations.

---

## 2. Requirements & User Stories

### User Story 1: Enterprise Taint-Source Benchmark
As a security researcher evaluating enterprise SAST engines:
I want to run scans against framework-annotated mirrors (`corpus/python-flask/`, `corpus/javascript-express/`, etc.)
So that scanners looking for `RemoteFlowSource` can identify entrypoints and track taint through multi-tier architectures without synthetic harness mismatches.

### User Story 2: Framework vs Standalone Delta Analysis
As an AppSec engineer comparing tools:
I want to compare a scanner's recall on standalone `corpus/python/` versus `corpus/python-flask/`
So that I can measure how much of a scanner's detection capability depends on framework-specific entrypoint signatures versus core semantic data-flow analysis.

### User Story 3: Deterministic Ground Truth & CI Integration
As a CI/CD platform engineer:
I want all framework mirrors to generate deterministic `gold.sarif.json` files validated by self-consistency and regression contract tests,
So that framework mirrors adhere to the identical zero-tolerance quality standards as the core corpus.
