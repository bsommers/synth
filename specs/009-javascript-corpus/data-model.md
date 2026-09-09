# Data Model: JavaScript Synthetic Vulnerability Corpus

**Feature**: `specs/009-javascript-corpus/spec.md`  
**Status**: Complete  

## 1. Directory Structure

The JavaScript corpus lives in `corpus/javascript/`, structured identically to prior languages:

```
corpus/javascript/
  ├── gold.sarif.json
  ├── cwe-020-improper-input-validation/
  │     ├── vuln_variant_1.js
  │     ├── vuln_variant_2.js
  │     ├── negative_1.js
  │     ├── negative_2.js (Prototype Discipline Negative)
  │     ├── vuln_interproc_1.js
  │     └── negative_interproc_1.js
  ├── cwe-022-path-traversal/
  │     ├── vuln_variant_1.js
  │     ├── vuln_variant_2.js
  │     ├── negative_1.js
  │     ├── negative_2.js (Prototype Discipline Negative)
  │     ├── vuln_interproc_1.js
  │     ├── negative_interproc_1.js
  │     ├── vuln_crossfile_1/
  │     │     ├── handler.js
  │     │     └── storage.js
  │     └── negative_crossfile_1/
  │           ├── handler.js
  │           └── storage.js
  ├── ... (17 CWE directories total)
```

---

## 2. In-Source Marker Conventions

All JavaScript markers use standard JavaScript line comments (`//`):

1. **Vulnerability Sink Marker**:
   ```javascript
   // GOLD: CWE-078
   child_process.exec(cmd);
   ```
   Must appear on the line immediately preceding the vulnerable sink statement.

2. **Taint Source Marker (Depth Samples Only)**:
   ```javascript
   // SOURCE: CWE-078
   function handleRequest(userInput) {
   ```
   Placed on the line immediately preceding the untrusted entrypoint function or parameter declaration.

3. **Negative Samples**:
   Must contain zero `GOLD:` markers and zero `SOURCE:` markers.

---

## 3. Taxonomy Mapping & Finding Counts

| CWE | Name | Single-Function Vulns | Interproc Vulns | Cross-File Groups | Total Gold Findings |
|---|---|---|---|---|---|
| **CWE-079** | Cross-Site Scripting | 3 | 1 | 1 | 5 |
| **CWE-089** | SQL Injection | 3 | 1 | 1 | 5 |
| **CWE-078** | OS Command Injection | 3 | 1 | 1 | 5 |
| **CWE-020** | Improper Input Validation | 2 | 1 | 0 | 3 |
| **CWE-022** | Path Traversal | 2 | 1 | 1 | 4 |
| **CWE-352** | Cross-Site Request Forgery | 2 | 0 | 0 | 2 |
| **CWE-434** | Unrestricted File Upload | 2 | 1 | 0 | 3 |
| **CWE-862** | Missing Authorization | 2 | 0 | 0 | 2 |
| **CWE-287** | Improper Authentication | 2 | 0 | 0 | 2 |
| **CWE-502** | Deserialization (Prototype Pollution) | 2 | 1 | 0 | 3 |
| **CWE-798** | Hardcoded Credentials | 2 | 0 | 0 | 2 |
| **CWE-918** | Server-Side Request Forgery | 2 | 1 | 0 | 3 |
| **CWE-306** | Missing Authentication for Critical Function | 2 | 0 | 0 | 2 |
| **CWE-269** | Improper Privilege Management | 2 | 0 | 0 | 2 |
| **CWE-094** | Code Injection | 2 | 1 | 0 | 3 |
| **CWE-863** | Incorrect Authorization | 2 | 0 | 0 | 2 |
| **CWE-276** | Incorrect Default Permissions | 2 | 0 | 0 | 2 |
| **Total** | **17 Classes** | **37** | **9** | **4** | **50 Findings** |
