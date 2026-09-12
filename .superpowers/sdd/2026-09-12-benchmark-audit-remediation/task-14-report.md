# Task 14 Report: Align Gold Markers, Reclassify Solidity CWE-918, Regenerate Gold SARIF

**Status:** DONE  
**Commit SHA:** `46ee0ae`  
**Branch:** `audit-remediation`  
**Date:** 2026-09-12

---

## Changes Made

### 1. Java GOLD Marker Moves (Issues #68, #69, #70)

Moved `// GOLD: CWE-NNN` from above method signature (class body level) to above the sink call (method body level) in 3 files:

| File | Marker | Sink |
|---|---|---|
| `corpus/java/cwe-306-missing-authentication-critical-function/vuln_variant_1.java` | `// GOLD: CWE-306` | `UserStore.resetAllPasswordsToDefault()` |
| `corpus/java/cwe-352-csrf/vuln_variant_1.java` | `// GOLD: CWE-352` | `Ledger.transfer(...)` |
| `corpus/java/cwe-862-missing-authorization/vuln_variant_1.java` | `// GOLD: CWE-862` | `AccountStore.delete(...)` |

`vuln_variant_2.java` files untouched (already correct).

### 2. Polyglot CWE-022 Marker Move (Issue #71)

- `corpus/polyglot-microservices/cwe-022-path-traversal/vuln_variant_1.py`
- Moved marker from above `os.path.join(...)` (intermediate) to above `open(target, "rb")` (actual sink).

### 3. Solidity CWE-918 → CWE-829 Reclassification (Issue #72)

- `git mv corpus/solidity/cwe-918-ssrf corpus/solidity/cwe-829-untrusted-call`
- Updated all `// GOLD: CWE-918` → `// GOLD: CWE-829` in 4 vuln files:
  - `vuln_variant_1.sol`, `vuln_variant_2.sol`, `vuln_interproc_1.sol`, `vuln_crossfile_1/CallDispatcher.sol`
- Updated all `// SOURCE: CWE-918` → `// SOURCE: CWE-829` in depth-flow files:
  - `vuln_interproc_1.sol`, `vuln_crossfile_1/CallProxy.sol`
- Updated `corpus/TAXONOMY.md`: general table row + Solidity table row (CWE-918/SWC-107/ssrf → CWE-829/SWC-112/untrusted-call)
- Updated `corpus/TECHNIQUE_MAPPING.md`: CWE-918/T1190 → CWE-829/T1195

### 4. Gold SARIF Regeneration

```
python3 tools/generate_gold.py --language java         → 57 findings
python3 tools/generate_gold.py --language solidity     → 32 findings
python3 tools/generate_gold.py --language polyglot-microservices → 7 findings
```

### 5. SHA256 Pin Updates (`tests/contract/test_gold_files_unchanged.py`)

| Language | Old Hash | New Hash |
|---|---|---|
| `java` | `cb8dc53d...` | `dd5e2d84...` |
| `solidity` | `5d1736fb...` | `23461449...` |
| `polyglot-microservices` | *(not pinned)* | `d536193e...` (added) |

---

## Test Output

```
pytest tests/contract/test_gold_files_unchanged.py -v
→ 18 passed in 0.02s

pytest tests/ -q
→ 518 passed in 4.42s
```

---

## Deviations / Notes

- **SOURCE markers also updated**: `vuln_interproc_1.sol` and `vuln_crossfile_1/CallProxy.sol` had `// SOURCE: CWE-918` depth-flow markers that also required updating to `// SOURCE: CWE-829`. The brief mentioned only GOLD markers, but `generate_gold.py` validates SOURCE markers against the directory class name and would fail otherwise.
- **TECHNIQUE_MAPPING.md also updated**: `validate_technique_mapping.py` validates all taxonomy CWE IDs against the mapping table. Without updating `TECHNIQUE_MAPPING.md`, 1 test would fail (`test_cli_standalone_validate_technique_mapping`). Added CWE-829/T1195 to replace CWE-918/T1190. This is a logically correct side-effect required by full test coverage.
