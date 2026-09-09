# Phase 0 Research: JavaScript Synthetic Vulnerability Corpus

**Feature**: `specs/009-javascript-corpus/spec.md`  
**Status**: Complete  

## §1. The JavaScript Safety Model & False-Positive Discipline Axis

### Context & Problem
Every language in the Synth corpus brings a distinct safety model and false-positive discipline axis:
- **Rust**: Gated danger behind the `unsafe` keyword (`requires_unsafe_boundary_negative`).
- **Zig**: Gated danger behind safety-disabling intrinsics (`@setRuntimeSafety(false)`, `@ptrCast`, `@ptrFromInt`) (`requires_safety_boundary_negative`).
- **C**: Ungated, unstructured memory model evaluated against banned-by-name standard library calls (`strcpy`, `memcpy`, `system`) (`requires_dangerous_function_negative`).
- **C++**: Hybrid model evaluated against RAII and smart-pointer encapsulation (`requires_raii_discipline_negative`).
- **Python**: Dynamic interpreted runtime evaluated against path-sanitization and boundary validation.

JavaScript runs in a single-threaded, event-driven, garbage-collected dynamic runtime (V8, SpiderMonkey, JavaScriptCore). It does not expose raw pointer manipulation, manual memory management, or explicit memory corruption. Instead, JavaScript's unique security hazards and naive linter false positives center around **Dynamic Property Access, Object Prototyping, and Asynchronous Control Flow**.

Linters and syntactic AST scanners (e.g. ESLint security rules, naive regex tools) frequently flag:
1. Any dynamic property write `target[key] = value` or `Object.assign()` as Prototype Pollution (CWE-502 / CWE-1321).
2. Any string interpolation into DOM properties (`textContent`, safe attributes) as XSS (CWE-079).
3. Any dynamic function invocation or dictionary dispatch as Code Injection (CWE-094).

### Decision
Define JavaScript's false-positive discipline rule as **Object Prototype & Safe Dynamic Property Discipline** (`requires_js_prototype_discipline_negative`).
A class flagged `requires_js_prototype_discipline_negative: yes` MUST provide a `negative_2.js` sample demonstrating safe dynamic property manipulation or safe object construction (e.g. `Object.create(null)`, `Map`, key allowlists, or defensive `Object.prototype.hasOwnProperty` checks), penalizing scanners that flag dynamic object manipulation by name or syntax alone.

### Flagged Classes for JavaScript Prototype Discipline (5 classes)
1. **CWE-502 (Deserialization of Untrusted Data / Prototype Pollution)**: `negative_2.js` uses `Object.create(null)` or validates keys against `__proto__`, `constructor`, and `prototype` before merging.
2. **CWE-094 (Code Injection)**: `negative_2.js` uses dynamic property dispatch against a strictly validated allowlist object without invoking `eval` or `Function`.
3. **CWE-020 (Improper Input Validation)**: `negative_2.js` uses strict object schema validation with key filtering.
4. **CWE-022 (Path Traversal)**: `negative_2.js` resolves and canonicalizes paths against a root directory with `path.resolve` and `startsWith`.
5. **CWE-079 (Cross-Site Scripting)**: `negative_2.js` assigns untrusted input strictly to safe text properties (`element.textContent`) or encodes HTML entities.

---

## §2. JavaScript CWE Top 25 Taxonomy Decisions

### Applicable Classes (17 classes)
JavaScript covers the identical 17 applicable CWE Top 25 classes as Python:
1. `CWE-079`: Cross-Site Scripting (needs 3rd variant)
2. `CWE-089`: SQL Injection (needs 3rd variant)
3. `CWE-078`: OS Command Injection (needs 3rd variant)
4. `CWE-020`: Improper Input Validation
5. `CWE-022`: Path Traversal
6. `CWE-352`: Cross-Site Request Forgery
7. `CWE-434`: Unrestricted Upload of File with Dangerous Type
8. `CWE-862`: Missing Authorization
9. `CWE-287`: Improper Authentication
10. `CWE-502`: Deserialization of Untrusted Data (Prototype Pollution)
11. `CWE-798`: Use of Hard-coded Credentials
12. `CWE-918`: Server-Side Request Forgery
13. `CWE-306`: Missing Authentication for Critical Function
14. `CWE-269`: Improper Privilege Management
15. `CWE-094`: Code Injection
16. `CWE-863`: Incorrect Authorization
17. `CWE-276`: Incorrect Default Permissions

### Omitted Classes (8 classes)
1. `CWE-787` (Out-of-bounds Write): Omitted (garbage-collected, auto-expanding arrays; no memory corruption).
2. `CWE-125` (Out-of-bounds Read): Omitted (returns `undefined` rather than reading memory).
3. `CWE-416` (Use After Free): Omitted (garbage-collected runtime).
4. `CWE-476` (NULL Pointer Dereference): Omitted (throws runtime `TypeError`, not a canonical SAST security target in dynamic runtimes).
5. `CWE-190` (Integer Overflow): Omitted (IEEE 754 double precision floats / safe integers up to $2^{53}-1$).
6. `CWE-362` (Race Condition): Omitted (single-threaded event loop).
7. `CWE-077` (Command Injection general): Subsumed by CWE-078.
8. `CWE-119` (Buffer Bounds): Subsumed by CWE-787 / CWE-125.

---

## §3. Depth Sample Architecture

### Flow-Bearing Classes (9 classes)
The 9 flow-bearing classes in JavaScript are:
- `CWE-020` (Improper Input Validation)
- `CWE-022` (Path Traversal)
- `CWE-078` (OS Command Injection)
- `CWE-079` (Cross-Site Scripting)
- `CWE-089` (SQL Injection)
- `CWE-094` (Code Injection)
- `CWE-434` (Unrestricted File Upload)
- `CWE-502` (Deserialization / Prototype Pollution)
- `CWE-918` (Server-Side Request Forgery)

### Depth Layout
- **9 Interprocedural Samples**: `vuln_interproc_1.js` (with `// SOURCE: CWE-XXX` at entry and `// GOLD: CWE-XXX` at sink) and `negative_interproc_1.js` (with sanitizer function).
- **4 Cross-File Groups**: `vuln_crossfile_1/` and `negative_crossfile_1/` across CWE-022, CWE-078, CWE-079, and CWE-089 using Node.js CommonJS exports (`handler.js`, `sink.js` / `database.js` / `storage.js`).

### Total Findings
- Single-function: 3 classes $\times$ 3 variants + 14 classes $\times$ 2 variants = **37 findings**
- Interprocedural: 9 classes $\times$ 1 variant = **9 findings**
- Cross-file: 4 classes $\times$ 1 group = **4 findings**
- **Total JavaScript Gold Findings = 50 findings** (matching Python).
