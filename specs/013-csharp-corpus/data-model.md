# Data Model: C# / .NET Synthetic Vulnerability Corpus

**Feature**: `specs/013-csharp-corpus/spec.md`  
**Status**: Draft  

## 1. Directory Structure

```text
corpus/csharp/
  ├── gold.sarif.json
  ├── cwe-020-improper-input-validation/
  ├── cwe-022-path-traversal/
  ├── cwe-078-os-command-injection/
  ├── cwe-079-cross-site-scripting/
  ├── cwe-089-sql-injection/
  ├── cwe-094-code-injection/
  ├── cwe-190-integer-overflow/
  ├── cwe-269-improper-privilege-management/
  ├── cwe-276-incorrect-default-permissions/
  ├── cwe-287-improper-authentication/
  ├── cwe-306-missing-authentication-critical-function/
  ├── cwe-352-csrf/
  ├── cwe-362-race-condition/
  ├── cwe-434-unrestricted-file-upload/
  ├── cwe-476-null-pointer-dereference/
  ├── cwe-502-deserialization-of-untrusted-data/
  ├── cwe-798-hardcoded-credentials/
  ├── cwe-862-missing-authorization/
  ├── cwe-863-incorrect-authorization/
  └── cwe-918-ssrf/
```

## 2. In-Source Marker Conventions

All C# markers use standard C# line comments (`//`):

1. **Vulnerability Sink Marker**:
   ```csharp
   // GOLD: CWE-078
   Process.Start("/bin/bash", "-c " + untrustedCommand);
   ```
2. **Taint Source Marker (Depth Samples Only)**:
   ```csharp
   // SOURCE: CWE-078
   public void HandleRequest(string untrustedCommand)
   ```
3. **Negative Samples**:
   Must contain zero `GOLD:` markers and zero `SOURCE:` markers.

## 3. Taxonomy Mapping & Finding Counts

| CWE | Name | Single-Function Vulns | Interproc Vulns | Cross-File Groups | Total Gold Findings |
|---|---|---|---|---|---|
| **CWE-079** | Cross-Site Scripting | 3 | 1 | 0 | 4 |
| **CWE-089** | SQL Injection | 3 | 1 | 1 | 5 |
| **CWE-078** | OS Command Injection | 3 | 1 | 1 | 5 |
| **CWE-020** | Improper Input Validation | 2 | 1 | 0 | 3 |
| **CWE-022** | Path Traversal | 2 | 1 | 1 | 4 |
| **CWE-352** | Cross-Site Request Forgery | 2 | 0 | 0 | 2 |
| **CWE-434** | Unrestricted File Upload | 2 | 1 | 0 | 3 |
| **CWE-862** | Missing Authorization | 2 | 0 | 0 | 2 |
| **CWE-476** | NULL Pointer Dereference | 2 | 0 | 0 | 2 |
| **CWE-287** | Improper Authentication | 2 | 0 | 0 | 2 |
| **CWE-190** | Integer Overflow | 2 | 1 | 0 | 3 |
| **CWE-502** | Deserialization of Untrusted Data | 2 | 1 | 0 | 3 |
| **CWE-798** | Hardcoded Credentials | 2 | 0 | 0 | 2 |
| **CWE-918** | Server-Side Request Forgery | 2 | 1 | 0 | 3 |
| **CWE-306** | Missing Authentication Critical Function | 2 | 0 | 0 | 2 |
| **CWE-362** | Race Condition | 2 | 0 | 0 | 2 |
| **CWE-269** | Improper Privilege Management | 2 | 0 | 0 | 2 |
| **CWE-094** | Code Injection | 2 | 1 | 1 | 4 |
| **CWE-863** | Incorrect Authorization | 2 | 0 | 0 | 2 |
| **CWE-276** | Incorrect Default Permissions | 2 | 0 | 0 | 2 |
| **Total** | **20 Classes** | **43** | **10** | **4** | **57 Findings** |
