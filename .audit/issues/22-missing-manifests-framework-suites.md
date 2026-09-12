# [task] Missing Manifests and Undeclared Dependencies in Framework Suites

## Problem
Framework suites (`corpus/go-gin/`, `corpus/javascript-express/`, `corpus/csharp-aspnet/`) lack root package manifests (`go.mod`, `package.json`, `.csproj`), causing automated compiler and linter audit scripts to fail dependency resolution.

## Proposed fix
Add standard manifest files to all framework directories and replace external framework imports in unit sanitizers with standard library implementations.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
