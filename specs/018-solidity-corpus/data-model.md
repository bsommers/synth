# Data Model: Solidity Smart Contracts Synthetic Vulnerability Corpus

**Feature**: `specs/018-solidity-corpus/spec.md`  
**Status**: In Progress  

## 1. Directory Structure

```text
corpus/solidity/
  ├── gold.sarif.json
  ├── cwe-020-improper-input-validation/
  ├── cwe-190-integer-overflow/
  ├── cwe-252-unchecked-call-return-value/
  ├── cwe-276-incorrect-default-permissions/
  ├── cwe-287-improper-authentication/
  ├── cwe-362-race-condition/
  ├── cwe-798-hardcoded-credentials/
  ├── cwe-841-reentrancy/
  ├── cwe-862-missing-authorization/
  └── cwe-918-ssrf/
```

## 2. In-Source Marker Conventions

All Solidity markers use standard single-line comments (`//`):

1. **Vulnerability Sink Marker**:
   ```solidity
   // GOLD: CWE-841
   (bool success, ) = msg.sender.call{value: amount}("");
   ```
2. **Taint Source Marker (Depth Samples Only)**:
   ```solidity
   // SOURCE: CWE-841
   function withdraw(uint256 amount) external {
   ```
3. **Negative Samples**:
   Must contain zero `GOLD:` markers and zero `SOURCE:` markers.

## 3. Taxonomy Mapping & Finding Counts

| CWE | SWC | Name | Single-Function Vulns | Interproc Vulns | Cross-File Groups | Total Gold Findings |
|---|---|---|---|---|---|---|
| **CWE-841** | SWC-107 | Reentrancy | 3 | 1 | 1 | 5 |
| **CWE-252** | SWC-104 | Unchecked Call Return Value | 2 | 1 | 1 | 4 |
| **CWE-190** | SWC-101 | Integer Overflow or Wraparound | 3 | 1 | 1 | 5 |
| **CWE-862** | SWC-105 | Missing Authorization | 2 | 0 | 0 | 2 |
| **CWE-287** | SWC-115 | Improper Authentication | 2 | 0 | 0 | 2 |
| **CWE-798** | SWC-100 | Hardcoded Credentials / Secrets | 2 | 0 | 0 | 2 |
| **CWE-362** | SWC-116 | Race Condition (Timestamp Dependence) | 2 | 0 | 0 | 2 |
| **CWE-276** | SWC-100 | Default Permissions / Visibility | 2 | 0 | 0 | 2 |
| **CWE-020** | SWC-128 | Improper Input Validation | 2 | 1 | 1 | 4 |
| **CWE-918** | SWC-107 | Arbitrary External Call | 2 | 1 | 1 | 4 |
| **Total** | | **10 Classes** | **22** | **5** | **5** | **32 Findings** |
