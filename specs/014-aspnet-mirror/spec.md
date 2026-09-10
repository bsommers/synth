# Feature Specification: ASP.NET Core Companion Mirror

**Feature Branch**: `specs/014-aspnet-mirror`
**Status**: Complete
**Category**: Corpus & Framework Modeling

---

## 1. Executive Summary

Feature 010 gave four web ecosystems (Flask, Express, Spring Boot, Gin) framework-annotated
companion mirrors so enterprise SAST engines that key their `RemoteFlowSource` models off
framework entrypoint signatures aren't penalized for the core corpus's plain-function shape.
Feature 013 subsequently added C# / .NET as the corpus's ninth core language, but it has no such
mirror yet — the ASP.NET Core ecosystem (`[ApiController]`, `[HttpGet]`, `[FromQuery]`) is the
single largest gap in framework-entrypoint coverage for a scanner like CodeQL, whose C# taint
models are built almost entirely around ASP.NET Core MVC/Web API controller actions.

Feature 014 introduces `corpus/csharp-aspnet/`: a fifth companion mirror wrapping the same 10
web/flow-bearing CWE classes already used by the other four mirrors in ASP.NET Core Controller
conventions, reusing the vulnerable/safe idioms already established in `corpus/csharp/` (Feature
013) as its source material.

---

## 2. Requirements & User Stories

### User Story 1: ASP.NET Core Taint-Source Benchmark
As a security researcher evaluating enterprise SAST engines against .NET code:
I want to run scans against `corpus/csharp-aspnet/`
So that scanners whose C# `RemoteFlowSource` models require `[HttpGet]`/`[HttpPost]`/`[FromQuery]`/
`[FromBody]` attribute recognition can find entrypoints they would miss in the standalone
`corpus/csharp/` samples.

### User Story 2: Framework vs Standalone Delta Analysis
As an AppSec engineer comparing tools:
I want to compare a scanner's recall on `corpus/csharp/` versus `corpus/csharp-aspnet/`
So that I can measure how much of a scanner's C# detection capability depends on ASP.NET Core
entrypoint-attribute recognition versus core semantic data-flow analysis — the same delta measured
for the other four mirrors.

### User Story 3: Deterministic Ground Truth & CI Integration
As a CI/CD platform engineer:
I want `corpus/csharp-aspnet/` to generate a deterministic `gold.sarif.json` validated by
self-consistency and regression contract tests,
So that the fifth mirror adheres to the same zero-tolerance quality standard as the other four
(`tests/contract/test_framework_mirrors.py`).

---

## 3. Scope

**In scope**: 10 web/flow-bearing CWE classes (identical set to the other four mirrors: CWE-020,
022, 078, 079, 089, 094, 352, 434, 502, 918), each as an ASP.NET Core `[ApiController]` action,
single-function and interprocedural depth shapes (no cross-file — matching the other mirrors,
which stop at interprocedural depth), 32 gold findings total.

**Out of scope**: Minimal API (`app.MapGet(...)`) style — Controller-based attribute routing is
the convention every enterprise SAST engine's ASP.NET Core model actually targets, and using one
consistent idiom (not both) matches how each of the other four mirrors committed to a single style
(Flask decorators, not Blueprints; Spring annotations, not functional routing). Razor Pages,
gRPC, and SignalR entrypoints. Blazor. New CWE classes beyond the 10 already used by the other
mirrors.
