# Tasks: Solidity Smart Contracts Synthetic Vulnerability Corpus

**Feature**: `specs/018-solidity-corpus/spec.md`  
**Status**: In Progress  

---

## Task Overview

| Task ID | Phase | Description | Status |
|---|---|---|---|
| **T001** | Tooling & Taxonomy | Register Solidity in `tools/generate_gold.py` and document taxonomy in `corpus/TAXONOMY.md` | Pending |
| **T002** | Corpus Authoring | Author CWE-841 (Reentrancy) & CWE-252 (Unchecked Call Return Value) with depth samples & safe discipline | Pending |
| **T003** | Corpus Authoring | Author CWE-190 (Integer Overflow), CWE-020 (Input Validation), CWE-918 (Arbitrary External Call) with depth samples | Pending |
| **T004** | Corpus Authoring | Author non-flow classes: CWE-862, CWE-287, CWE-798, CWE-362, CWE-276 with safe discipline | Pending |
| **T005** | Gold Generation | Generate `corpus/solidity/gold.sarif.json` and verify structural compliance | Pending |
| **T006** | Test Suite | Author `tests/contract/test_solidity_discipline.py` and overflagging SARIF fixture | Pending |
| **T007** | Test Suite | Update `test_corpus_self_consistency.py`, `test_depth_sink_discipline.py`, and `test_gold_files_unchanged.py` | Pending |
| **T008** | Metrics & Reporting | Update `tools/generate_badges.py`, `tools/generate_dashboard.py`, and `corpus/STATUS.md` | Pending |
| **T009** | Verification | Run full pytest suite ensuring 100% pass across all unit and contract tests | Pending |
