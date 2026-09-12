# [feature] SARIF uriBaseId and originalUriBaseIds Resolution in Comparators

## Problem
In `tools/evaluate_scanner.py` (lines 70-78), the SARIF extractor only reads `physicalLocation.artifactLocation.uri`, ignoring `uriBaseId` and `run.originalUriBaseIds`. Standard SARIF outputs from CodeQL, Snyk, and GitHub Advanced Security that use `%SRCROOT%` or custom URI base identifiers fail to resolve.

## Proposed fix
Parse `run.originalUriBaseIds` and prepend the base URI when `artifactLocation.uriBaseId` is present.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
