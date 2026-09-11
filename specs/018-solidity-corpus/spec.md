# Feature Specification: Solidity Smart Contracts Synthetic Vulnerability Corpus

**Feature Branch**: `specs/018-solidity-corpus`  
**Status**: In Progress  
**Category**: Language Corpus & Smart Contract Security Discipline  

---

## 1. Executive Summary

Feature 018 introduces the **Solidity Smart Contracts Synthetic Vulnerability Corpus** (`corpus/solidity/`) covering 10 applicable smart contract security weakness classes mapped to both MITRE CWE and Smart Contract Weakness Classification (SWC).

Solidity contracts execute in the Ethereum Virtual Machine (EVM) environment, where:
1. Code execution is immutable once deployed.
2. State transitions and value transfers occur atomically within transactions.
3. Vulnerabilities directly result in unrecoverable financial theft or denial of service.

Static analysis scanners for Solidity (such as Slither, Mythril, Securify, and 4naly3er) frequently encounter unique domain challenges:
- **Reentrancy (CWE-841 / SWC-107)**: External calls handing control flow to untrusted recipient contracts before state updates.
- **Unchecked Call Return Values (CWE-252 / SWC-104)**: Low-level call booleans ignored rather than reverted.
- **Integer Overflow (CWE-190 / SWC-101)**: Unchecked arithmetic in older versions or inside `unchecked {}` blocks in Solidity 0.8+.
- **Missing Authorization & Authentication (CWE-862, CWE-287 / SWC-105, SWC-115)**: Unprotected sensitive functions or phishing-prone `tx.origin` checks.
- **Arbitrary External Calls (CWE-918 / SWC-107)**: User-controlled target addresses invoking low-level calls or delegatecalls.

Feature 018 establishes ground truth for Solidity SAST benchmarking, pairing vulnerable patterns with industry-standard defensive discipline (OpenZeppelin `ReentrancyGuard`, `Ownable`, `SafeERC20`, and `SafeMath`).

---

## 2. Requirements & User Stories

### User Story 1: Benchmark Solidity SAST Scanners
As a smart contract security researcher:
I want to benchmark SAST scanners against `corpus/solidity/`
So that I can objectively measure precision, recall, and F1 score against standardized SARIF ground truth for Solidity contracts.

### User Story 2: Smart Contract Safe Discipline Verification
As an AppSec engineer:
I want negative test cases implementing canonical defensive patterns (Checks-Effects-Interactions, OpenZeppelin `ReentrancyGuard`, `Ownable`, `SafeERC20`)
So that I can verify that scanners do not produce false positives on sound, guarded smart contracts.

### User Story 3: Inter-procedural & Cross-Contract Depth Tracking
As a static analysis tool author:
I want Solidity depth samples crossing internal function and cross-contract boundaries with SARIF `codeFlows` tracking
So that I can evaluate whether taint engines correctly track data flow across contract calls and internal library functions.

---

## 3. Acceptance Criteria

- **AC-1**: Exactly 10 smart contract classes authored under `corpus/solidity/`.
- **AC-2**: All flow-bearing classes (`is_flow_bearing: true`) provide single-function, inter-procedural, and cross-file variants.
- **AC-3**: High-priority classes (CWE-841 and CWE-190) satisfy `needs_3rd_variant: yes` with 3 vulnerable variants.
- **AC-4**: Deterministic SARIF gold file generated at `corpus/solidity/gold.sarif.json`.
- **AC-5**: Contract tests `test_corpus_self_consistency.py`, `test_depth_sink_discipline.py`, and `test_gold_files_unchanged.py` pass.
- **AC-6**: Safe discipline negative suite `test_solidity_discipline.py` verifies zero false positives on sound contracts.
