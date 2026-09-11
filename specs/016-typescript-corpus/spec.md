# Feature Specification: TypeScript Synthetic Vulnerability Corpus

**Feature Branch**: `specs/016-typescript-corpus`  
**Status**: In Progress  
**Category**: Language Corpus & Type-System Discipline  

---

## 1. Executive Summary

Feature 016 introduces the **TypeScript Synthetic Vulnerability Corpus** (`corpus/typescript/`) covering all 17 applicable CWE Top 25 vulnerability classes. TypeScript brings static typing, branded nominal types, type guards (`val is Type`), and compile-time discrimination to the JavaScript runtime.

SAST scanners analyzing TypeScript must handle both ECMAScript runtime dynamic behavior and TypeScript-specific AST/type structures. Naive scanners often commit two opposing errors:
1. **False Negatives via Type Casts**: Believing an `as string` or `as SafeData` cast sanitizes untrusted input.
2. **False Positives on Type Guards**: Flagging sinks reached through strict user-defined type-guard predicates (`function isSafePath(p: unknown): p is SafePath`) where the compiler enforces runtime branch validation.

Feature 016 models TypeScript's type-safety boundaries, inter-procedural depth, and cross-file modules with full SARIF gold standard verification.

---

## 2. Requirements & User Stories

### User Story 1: Benchmark TypeScript SAST Scanners
As a security researcher:
I want to benchmark SAST scanners against `corpus/typescript/`
So that I can evaluate their precision, recall, and F1 score against typed JavaScript/TypeScript codebases.

### User Story 2: Type-Guard Discipline Verification
As an AppSec engineer:
I want to test whether scanners over-flag validated type-guarded code paths or under-flag unsafe type assertions (`as string`)
So that I can separate scanners with true semantic taint analysis from regex/syntactic pattern matchers.

### User Story 3: Depth & Flow Fidelity
As a static analysis developer:
I want TypeScript depth samples across function and file boundaries with full SARIF `codeFlows` tracking
So that I can verify source-to-sink taint propagation across TypeScript imports/exports.
