### Task 14: Align Gold Markers in Java and Polyglot Suites, Reclassify Solidity CWE-918, and Regenerate Gold SARIF (#68, #69, #70, #71, #72)

**Files:**
- Modify: `corpus/java/cwe-306-missing-authentication-critical-function/vuln_variant_1.java`
- Modify: `corpus/java/cwe-352-csrf/vuln_variant_1.java`
- Modify: `corpus/java/cwe-862-missing-authorization/vuln_variant_1.java`
- Modify: `corpus/polyglot-microservices/cwe-022-path-traversal/vuln_variant_1.py`
- Rename dir: `corpus/solidity/cwe-918-ssrf/` → `corpus/solidity/cwe-829-untrusted-call/`
- Update GOLD marker CWE IDs in all .sol files in that directory
- Modify: `corpus/TAXONOMY.md` (update CWE-918 → CWE-829 entry)
- Regenerate: `corpus/java/gold.sarif.json`, `corpus/solidity/gold.sarif.json`, `corpus/polyglot-microservices/gold.sarif.json`
- Update: `tests/contract/test_gold_files_unchanged.py` (SHA256 pins for java, solidity, and add polyglot-microservices)
- Test: `tests/contract/test_gold_files_unchanged.py`, `tests/contract/test_polyglot_microservices.py` (if exists), `tests/contract/test_solidity_discipline.py` (if exists)

**Background — read carefully:**

### 1. Java GOLD markers are on method signature lines (wrong)

Current state of 3 java vuln_variant_1 files:
```java
// corpus/java/cwe-306.../vuln_variant_1.java — marker on line 2, above method signature
public class vuln_variant_1 {
    // GOLD: CWE-306        ← WRONG: this is line 2 (above the method name)
    public void resetAllPasswords() {
        UserStore.resetAllPasswordsToDefault();  ← should be here (the actual sink call)
    }
```

Same pattern in cwe-352 and cwe-862 vuln_variant_1 files.

**Fix:** Move the `// GOLD: CWE-NNN` comment to sit ABOVE the sink call inside the method body:
```java
public class vuln_variant_1 {
    public void resetAllPasswords() {
        // GOLD: CWE-306
        UserStore.resetAllPasswordsToDefault();
    }
```

Do the same for:
- `cwe-352-csrf/vuln_variant_1.java`: move marker to above `Ledger.transfer(...)` call
- `cwe-862-missing-authorization/vuln_variant_1.java`: move marker to above `AccountStore.delete(...)` call

**Note:** `vuln_variant_2.java` already has the marker in the correct position — do NOT modify those files.

### 2. Polyglot CWE-022 marker is above the assignment, not the sink

Current state:
```python
def read_storage_blob(storage_root: str, blob_path: str) -> bytes:
    # GOLD: CWE-022       ← WRONG: above os.path.join (not the sink)
    target = os.path.join(storage_root, blob_path)
    with open(target, "rb") as f:   ← actual sink (open())
        return f.read()
```

**Fix:** Move marker to be above the `open()` call:
```python
def read_storage_blob(storage_root: str, blob_path: str) -> bytes:
    target = os.path.join(storage_root, blob_path)
    # GOLD: CWE-022
    with open(target, "rb") as f:
        return f.read()
```

### 3. Reclassify Solidity CWE-918 directory to CWE-829

The `corpus/solidity/cwe-918-ssrf/` suite describes arbitrary external smart contract calls — which is correctly SWC-112 / CWE-829 (Inclusion of Functionality from Untrusted Control Sphere), not CWE-918 (SSRF which is specific to server-side HTTP requests).

**Steps:**
a. Rename the directory:
```bash
git mv corpus/solidity/cwe-918-ssrf corpus/solidity/cwe-829-untrusted-call
```
b. In all .sol files within `corpus/solidity/cwe-829-untrusted-call/`:
   - Find `// GOLD: CWE-918` and replace with `// GOLD: CWE-829`
   These files contain GOLD markers: vuln_variant_1.sol, vuln_variant_2.sol, vuln_interproc_1.sol, vuln_crossfile_1/CallDispatcher.sol
c. Update `corpus/TAXONOMY.md`: find CWE-918 entry under solidity and change to CWE-829, update description.

### 4. Regenerate Gold SARIF

After all marker changes:
```bash
python3 tools/generate_gold.py --language java
python3 tools/generate_gold.py --language solidity
python3 tools/generate_gold.py --language polyglot-microservices
```

### 5. Update SHA256 pins in test_gold_files_unchanged.py

After regeneration, compute new hashes:
```bash
sha256sum corpus/java/gold.sarif.json corpus/solidity/gold.sarif.json corpus/polyglot-microservices/gold.sarif.json
```

In `tests/contract/test_gold_files_unchanged.py`:
- Update `"java"` hash (currently `cb8dc53d860dc723ce9a50dab26e0fa4d23e0194a69e9ff9229817b73396e0c3`)
- Update `"solidity"` hash (currently `5d1736fb9deafb2132621ed14f58d69aafe86923da9c2bb66fffb3d0354ca82f`)
- Add `"polyglot-microservices"` with the new hash (currently not in EXPECTED_SHA256)
  - Current pre-change hash: `6d582fbcf00b776e3fce9c658663251db43aaf48154d8b46a5c94fc738b9c6f4`

**Requirements:**
1. Move Java CWE-306/352/862 vuln_variant_1 markers to body sinks
2. Move Polyglot CWE-022 vuln_variant_1 marker to `open()` line
3. `git mv` Solidity dir and update CWE-918 → CWE-829 in all .sol files and TAXONOMY.md
4. Regenerate all three gold SARIFs with `python3 tools/generate_gold.py`
5. Update SHA256 pins (java, solidity, add polyglot-microservices) in test_gold_files_unchanged.py
6. Run: `pytest tests/contract/test_gold_files_unchanged.py -v`
7. Run: `pytest tests/ -q` — must be 100% pass
8. Commit: `fix(gold): align Java and Polyglot sink markers, reclassify Solidity arbitrary call, and update SHA256 pins (#68, #69, #70, #71, #72)`

**IMPORTANT — Constraints:**
- Never hand-edit gold.sarif.json — ALWAYS regenerate using `python3 tools/generate_gold.py`
- Use `git mv` for the directory rename so git tracks the rename correctly
- After renaming solidity dir, the `python3 tools/generate_gold.py --language solidity` should pick up the new directory name automatically (it scans `corpus/solidity/`)

**Git state:** HEAD is at commit `97887ae` (task 13 — iac JSON fix + gold regen).

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-14-report.md`
