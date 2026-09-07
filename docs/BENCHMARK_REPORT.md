# Real-Scanner Benchmark & Flow-Fidelity Report

Comprehensive evaluation of off-the-shelf static analysis tools against the Synth benchmark corpus, incorporating baseline sink-proximity metrics, depth-shape recall degradation, SARIF `codeFlows` flow-fidelity scoring, and MITRE ATT&CK / ATLAS technique rollups.

---

## Executive Summary

Four off-the-shelf security scanners were benchmarked across six scanner/language configurations:
- **[Semgrep 1.176.1](https://semgrep.dev/)** (`p/security-audit` ruleset) on Python, Go, and Java
- **[Bandit 1.9.4](https://bandit.readthedocs.io/)** on Python
- **[flawfinder 2.0.20](https://dwheeler.com/flawfinder/)** on C
- **[gosec (latest)](https://github.com/securego/gosec)** on Go

### Key Takeaways

1. **Zero Flow Fidelity in Current Open-Source SAST**:
   None of the evaluated scanners reported valid SARIF `codeFlows` on depth samples (`flow_matched = 0`). Every true positive that landed on an interprocedural or cross-file sample was scored as `no_flow_reported` — confirming that existing tools flag sinks without verifying or reporting the end-to-end dataflow path.
2. **Name-Matching vs. Taint-Tracking Dichotomy**:
   - **Name-matching scanners** (*flawfinder*, *gosec*) exhibit **depth-invariant recall** (1.000 across single-function, interprocedural, and cross-file) on classes like CWE-078 and CWE-022 because their rules trigger purely on function identifiers (`system()`, `os.ReadFile()`) regardless of untrusted origin.
   - **Taint-matching scanners** (*Semgrep*) suffer **severe degradation at depth**: Semgrep's SQL injection recall drops from `0.667` on single-function variants to `0.000` on interprocedural and cross-file variants when string concatenation moves across function or file boundaries.
3. **Threat-Informed Coverage Gaps**:
   Aggregating findings by MITRE ATT&CK techniques reveals heavy concentration in **Command and Scripting Interpreter (`T1059`)** and **Exploit Public-Facing Application (`T1190`)**, with almost zero coverage for **Exploitation for Privilege Escalation / Memory Safety (`T1068`)** or Business-Logic weaknesses.

---

## Overall Benchmark Results

Metrics computed via `tools/evaluate_scanner.py` against the gold standard SARIF ground truth:

| Scanner | Target Language | Config / Ruleset | Ground Truth | TP | FP | FN | Precision | Recall | F1 Score |
|---|---|---|---|---|---|---|---|---|---|
| **Semgrep 1.176.1** | Python | `p/security-audit` | 50 | 4 | 1 | 46 | 0.8000 | 0.0800 | 0.1455 |
| **Bandit 1.9.4** | Python | default | 50 | 10 | 23 | 40 | 0.3030 | 0.2000 | 0.2410 |
| **Semgrep 1.176.1** | Go | `p/security-audit` | 57 | 2 | 0 | 55 | 1.0000 | 0.0351 | 0.0678 |
| **gosec (latest)** | Go | default | 57 | 9 | 11 | 48 | 0.4500 | 0.1579 | 0.2338 |
| **Semgrep 1.176.1** | Java | `p/security-audit` | 57 | 8 | 2 | 49 | 0.8000 | 0.1404 | 0.2388 |
| **flawfinder 2.0.20** | C | `--sarif` | 65 | 5 | 21 | 60 | 0.1923 | 0.0769 | 0.1099 |

*Note*: Rules were mapped to their corresponding `CWE-NNN` taxonomy IDs via `scripts/remap_scanner_output.py`. Out-of-taxonomy alerts were excluded so scanners are not penalized for rules targeting unbenchmarked classes.

---

## Analysis Depth: Recall by Sample Shape

Holding class coverage fixed by restricting to the **detectable classes** (classes where the scanner caught at least one single-function variant) isolates whether a scanner actually traverses functional and architectural boundaries:

| Scanner | Language | Detectable Classes | `single_function` | `interprocedural` | `cross_file` |
|---|---|---|---|---|---|
| **Semgrep 1.176.1** | Python | CWE-078, CWE-502 | 3/5 (0.600) | 1/2 (0.500) | **0/1 (0.000)** |
| **Bandit 1.9.4** | Python | CWE-078, CWE-089, CWE-502 | 7/8 (0.875) | 2/3 (0.667) | 1/2 (0.500) |
| **Semgrep 1.176.1** | Go | CWE-089 | 2/3 (0.667) | **0/1 (0.000)** | **0/1 (0.000)** |
| **gosec (latest)** | Go | CWE-022, CWE-078, CWE-276 | 5/7 (0.714) | **2/2 (1.000)** | **2/2 (1.000)** |
| **Semgrep 1.176.1** | Java | CWE-089, CWE-094, CWE-276, CWE-502 | 6/9 (0.667) | 2/3 (0.667) | **0/1 (0.000)** |
| **flawfinder 2.0.20** | C | CWE-078 | 3/3 (1.000) | **1/1 (1.000)** | **1/1 (1.000)** |

### Observations on Depth
- **Java Semgrep depth hits**: Semgrep detected `vuln_interproc_1.java` for CWE-094 (`ScriptEngine.eval`) and CWE-502 (`ObjectInputStream.readObject`), which are banned-by-name APIs that Semgrep flags unconditionally.
- **Cross-File Barrier**: Semgrep scored **0.000 cross-file recall** across all three languages (Python, Go, Java).
- **Bandit Cross-File Hit**: Bandit detected `vuln_crossfile_1/` for CWE-078 solely because the sink invokes `os.system()`, which Bandit's `B605` rule matches unconditionally by name.

---

## Flow-Fidelity Partial-Credit Scoring (Feature 007)

Using `tools/score_codeflows.py`, each scanner's true positive alerts on depth-bearing samples were evaluated for valid `codeFlows` paths connecting the true source to the vulnerable sink (line tolerance = 3):

| Scanner | Language | Depth TP Eligible | `flow_matched` (True Taint Trace) | `flow_wrong_source` (Broken Origin) | `no_flow_reported` (Sink Only) | Flow Fidelity Rate |
|---|---|---|---|---|---|---|
| **Semgrep 1.176.1** | Python | 1 | 0 | 0 | 1 | **0.0%** |
| **Bandit 1.9.4** | Python | 3 | 0 | 0 | 3 | **0.0%** |
| **Semgrep 1.176.1** | Go | 0 | 0 | 0 | 0 | N/A (0 TP at depth) |
| **gosec (latest)** | Go | 4 | 0 | 0 | 4 | **0.0%** |
| **Semgrep 1.176.1** | Java | 2 | 0 | 0 | 2 | **0.0%** |
| **flawfinder 2.0.20** | C | 2 | 0 | 0 | 2 | **0.0%** |

### Significance
While tools like `gosec` and `flawfinder` appear to achieve 100% recall at depth, `score_codeflows.py` conclusively demonstrates that **0% of these alerts represent validated dataflow paths**. They are sink-only alerts (`no_flow_reported = 100%`).

---

## MITRE ATT&CK & ATLAS Technique Breakdown

Evaluation results rolled up by MITRE enterprise ATT&CK and ATLAS technique IDs (via `corpus/TECHNIQUE_MAPPING.md`):

| Technique ID | Technique Name | Semgrep (Py) | Bandit (Py) | Semgrep (Go) | gosec (Go) | Semgrep (Java) | flawfinder (C) |
|---|---|---|---|---|---|---|---|
| **T1059** | Command and Scripting Interpreter | 3 TP / 0 FP | 5 TP / 6 FP | 0 TP / 0 FP | 4 TP / 3 FP | 0 TP / 0 FP | 5 TP / 12 FP |
| **T1059.007** | JavaScript Execution | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 2 TP / 0 FP | 0 TP / 0 FP |
| **T1190** | Exploit Public-Facing Application | 0 TP / 0 FP | 3 TP / 12 FP | 2 TP / 0 FP | 0 TP / 0 FP | 3 TP / 0 FP | 0 TP / 3 FP |
| **AML.T0010** | ML Model Access (Deserialization) | 1 TP / 1 FP | 2 TP / 5 FP | 0 TP / 0 FP | 0 TP / 0 FP | 1 TP / 1 FP | 0 TP / 0 FP |
| **T1005** | Data from Local System | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 3 TP / 3 FP | 0 TP / 0 FP | 0 TP / 0 FP |
| **T1083** | File and Directory Discovery | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 3 TP / 3 FP | 0 TP / 0 FP | 0 TP / 0 FP |
| **T1078** | Valid Accounts / Permissions | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 2 TP / 1 FP | 0 TP / 0 FP |
| **T1068** | Exploitation for Privilege Escalation | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP | 0 TP / 0 FP |

---

## Detailed Scanner Analysis

### 1. Semgrep 1.176.1 (`p/security-audit`)
- **Strengths**: Very high precision when it fires (0.800 Python, 1.000 Go, 0.800 Java). Rarely triggers spurious false positives on path-sanitized negatives.
- **Weaknesses**: Cannot follow dataflow across interprocedural or file boundaries. Rules for complex injections (CWE-089) fail as soon as taint moves into helper functions.
- **Flow Fidelity**: Emits SARIF results without `codeFlows` metadata.

### 2. Bandit 1.9.4 (Python)
- **Strengths**: Catches simple dangerous calls (`pickle.loads`, `os.system`, formatted SQL strings) with good single-function recall (`0.875`).
- **Weaknesses**: High false positive rate (23 FPs; Precision 0.303). Fires indiscriminately on path-sanitized negatives because it cannot verify whether sanitization occurred.
- **Flow Fidelity**: Native JSON converter outputs point locations; no path tracing.

### 3. gosec (Go)
- **Strengths**: High detection of filesystem and execution sinks (`os.ReadFile`, `exec.Command`).
- **Weaknesses**: Purely syntactic; cannot recognize parameterized command arrays or allowlist canonicalization, generating 11 FPs (Precision 0.450).
- **Flow Fidelity**: Emits SARIF v2.1.0 with standard locations; zero `codeFlows`.

### 4. flawfinder 2.0.20 (C)
- **Strengths**: 100% recall on detectable CWE-078 command injection.
- **Weaknesses**: Complete blindness to operator sinks (CWE-787 out-of-bounds write, CWE-125 out-of-bounds read, CWE-190 integer overflow score 0/65). Generates 21 false positives on safe buffer operations (Precision 0.192).
- **Flow Fidelity**: Regex/lexical matching only; no dataflow modeling.

---

## Reproducibility

To re-run and verify these benchmark measurements:

```bash
# 1. Setup scanner toolchains
./scripts/setup_scanners.sh

# 2. Run scan pipeline and print metrics
./scripts/run_scanners.sh

# 3. Score flow fidelity and technique rollups
python tools/score_codeflows.py \
  --gold corpus/python/gold.sarif.json \
  --scanner .scanners/out/semgrep-python.remapped.sarif.json
```
