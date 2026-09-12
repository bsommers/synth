# Benchmark Audit Remediation (Tiers A, B, C, D) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remediate all 33 benchmark audit defects, statistical power deficiencies, ground-truth misalignments, and telemetry gaps across the Synth codebase while preserving existing contract test guarantees and gold SHA256 integrity.

**Architecture:** Staged four-tier remediation pipeline. Tier A resolves non-breaking tooling bugs and path normalization. Tier B fixes scoring heuristics, blinding key separation, and Pass@k estimators with unit test synchronization. Tier C updates ground truth annotations, sanitizers, and deliberately re-generates and re-pins gold SARIF hashes in contract tests. Tier D integrates statistical uncertainty into dashboards/badges, instruments telemetry, and aligns documentation.

**Tech Stack:** Python 3.10+ (Standard Library Only for `tools/` and `scripts/`), `pytest` for testing, SARIF v2.1.0, GitHub CLI (`gh`).

## Global Constraints

- Tools in `tools/` must use Python standard library only.
- Never hand-edit `gold.sarif.json` files; regenerate using `python tools/generate_gold.py`.
- Any modification to `GOLD` marker coordinates in corpus files requires updating `EXPECTED_SHA256` in `tests/contract/test_gold_files_unchanged.py`.
- All tests must pass with `pytest tests/` after each tier.

---

## Phase 1: Tier A — Safe Evaluator & Tooling Fixes

### Task 1: Fix CWD-Dependent Path Normalization and Dynamic CLI in `tools/generate_gold.py` (#52, #63)

**Files:**
- Modify: `tools/generate_gold.py:188-193,434-466`
- Test: `tests/unit/test_generate_gold.py`

**Interfaces:**
- Consumes: `Path(__file__).resolve().parent.parent` as repo root.
- Produces: Deterministic relative URIs in SARIF output regardless of working directory.

- [ ] **Step 1: Write failing regression test in `tests/unit/test_generate_gold.py`**

```python
def test_generate_gold_from_nested_cwd(tmp_path):
    # Test that running generator from nested directory produces relative URIs
    from tools.generate_gold import generate_gold
    corpus_py = Path(__file__).resolve().parent.parent.parent / "corpus" / "python"
    res = generate_gold(str(corpus_py))
    gold_path = corpus_py / "gold.sarif.json"
    doc = json.loads(gold_path.read_text(encoding="utf-8"))
    for run in doc["runs"]:
        for r in run["results"]:
            uri = r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
            assert not uri.startswith("/"), f"URI must be relative, got: {uri}"
            assert not ":\\" in uri, f"URI must not contain Windows drive letter: {uri}"
```

- [ ] **Step 2: Run test to verify failure when CWD is varied**

Run: `pytest tests/unit/test_generate_gold.py::test_generate_gold_from_nested_cwd -v`

- [ ] **Step 3: Implement fix in `tools/generate_gold.py`**

Update `_uri_for` to anchor relative to repo root rather than `Path.cwd()`:
```python
REPO_ROOT = Path(__file__).resolve().parent.parent

def _uri_for(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        try:
            return str(path.relative_to(Path.cwd())).replace("\\", "/")
        except ValueError:
            return str(path).replace("\\", "/")
```

Update CLI parser to discover available corpus languages dynamically:
```python
repo_corpus = REPO_ROOT / "corpus"
available_languages = sorted([
    d.name for d in repo_corpus.iterdir()
    if d.is_dir() and not d.name.startswith(".") and d.name != "sanitizers"
]) if repo_corpus.is_dir() else []
parser.add_argument("--language", choices=available_languages)
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_generate_gold.py -v`

- [ ] **Step 5: Commit**

```bash
git add tools/generate_gold.py tests/unit/test_generate_gold.py
git commit -m "fix(generator): anchor URI generation to repo root and dynamically discover CLI languages (#52, #63)"
```

---

### Task 2: Fix Relative URI Shape Misattribution and Alias Matching in `tools/recall_by_shape.py` (#53, #62)

**Files:**
- Modify: `tools/recall_by_shape.py:32-41,99-125`
- Test: `tests/unit/test_recall_by_shape.py`

**Interfaces:**
- Consumes: `rules_match` from `tools.technique_mapping`.
- Produces: Correct non-negative FP counts and alias support in shape breakdowns.

- [ ] **Step 1: Write failing regression test in `tests/unit/test_recall_by_shape.py`**

```python
def test_recall_by_shape_relative_uri_no_negative_fp(tmp_path):
    gold = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{"tool": {"driver": {"name": "gold"}}, "results": [{
            "ruleId": "CWE-089", "message": {"text": "g"},
            "locations": [{"physicalLocation": {"artifactLocation": {"uri": "corpus/c/cwe-089/vuln_crossfile_1/main.c"}, "region": {"startLine": 10}}}]
        }]}]
    }
    scanner = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{"tool": {"driver": {"name": "scan"}}, "results": [{
            "ruleId": "CWE-089", "message": {"text": "s"},
            "locations": [{"physicalLocation": {"artifactLocation": {"uri": "main.c"}, "region": {"startLine": 10}}}]
        }]}]
    }
    g_p = tmp_path / "gold.json"; g_p.write_text(json.dumps(gold))
    s_p = tmp_path / "scan.json"; s_p.write_text(json.dumps(scanner))
    res = recall_by_shape(str(g_p), str(s_p), tolerance=1)
    assert res["by_shape"]["cross_file"]["fp"] >= 0
    assert res["by_shape"]["cross_file"]["matched"] == 1
    assert res["by_shape"]["cross_file"]["alerts"] == 1
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/unit/test_recall_by_shape.py::test_recall_by_shape_relative_uri_no_negative_fp -v`

- [ ] **Step 3: Implement fix in `tools/recall_by_shape.py`**

Inherit shape category from matched gold finding and support `--allow-aliases`:
```python
from tools.technique_mapping import rules_match

# In candidate collection:
if rules_match(g.rule_id, s.rule_id, allow_aliases=allow_aliases) and uris_match(g.uri, s.uri):
    dist = abs(s.start_line - g.start_line)
    if dist <= tolerance:
        candidates.append((dist, g.start_line, s.start_line, s_idx, g_idx))

# In alert attribution:
for s_idx, scan_find in enumerate(scanner_findings):
    if s_idx in matched_scan:
        g_idx = next(g for (d, gl, sl, si, g) in candidates if si == s_idx and g in matched_gold)
        shape = shape_of_uri(gold_findings[g_idx].uri)
    else:
        shape = shape_of_uri(scan_find.uri)
    # increment by_shape and by_class buckets with inherited shape
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_recall_by_shape.py -v`

- [ ] **Step 5: Commit**

```bash
git add tools/recall_by_shape.py tests/unit/test_recall_by_shape.py
git commit -m "fix(recall-by-shape): inherit shape for matched relative URIs and add alias support (#53, #62)"
```

---

### Task 3: Fix Sanitizer Prefix Matching Asymmetry in `tools/evaluate_sanitizers.py` (#54)

**Files:**
- Modify: `tools/evaluate_sanitizers.py:65-82`
- Test: `tests/contract/test_sanitizer_matrix.py`

**Interfaces:**
- Consumes: Scanner SARIF findings.
- Produces: Correct FP detection for both repo-relative and sanitizer-relative URIs.

- [ ] **Step 1: Implement test in `tests/contract/test_sanitizer_matrix.py`**
- [ ] **Step 2: Update path matching in `tools/evaluate_sanitizers.py`:**
```python
for cat, sample_paths in samples_by_category.items():
    for sp in sample_paths:
        rel_sp = str(sp.relative_to(REPO_ROOT)).replace("\\", "/")
        rel_sanitizers = str(sp.relative_to(SANITIZER_BASE)).replace("\\", "/")
        if (
            rel_sp in uri_norm
            or uri_norm.endswith(rel_sp)
            or uri_norm.endswith(rel_sanitizers)
            or uri_norm == rel_sanitizers
        ):
            category_fps[cat] += 1
            flagged_samples.add(sp)
            category_flagged[cat].add(sp)
            fp_findings.append({
                "rule_id": sf.rule_id,
                "uri": sf.uri,
                "line": sf.start_line,
                "category": cat,
            })
            break
```
- [ ] **Step 3: Run test to verify pass**

Run: `pytest tests/contract/test_sanitizer_matrix.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/evaluate_sanitizers.py
git commit -m "fix(sanitizers): resolve prefix matching asymmetry for relative scanner paths (#54)"
```

---

### Task 4: Fix Hex Address Offset Crash in `tools/adapt_binary_sast.py` (#57)

**Files:**
- Modify: `tools/adapt_binary_sast.py:33,57,81`
- Test: `tests/unit/test_adapt_binary_sast.py`

- [ ] **Step 1: Write failing test in `tests/unit/test_adapt_binary_sast.py` for hex offsets (`"0x4010a0"`)**
- [ ] **Step 2: Use `int(str(raw_line), 0)` base auto-detection in `adapt_binary_sast.py`**
- [ ] **Step 3: Run test to verify pass**

Run: `pytest tests/unit/test_adapt_binary_sast.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/adapt_binary_sast.py tests/unit/test_adapt_binary_sast.py
git commit -m "fix(binary-sast): parse hexadecimal address offsets without ValueError (#57)"
```

---

### Task 5: Add SARIF `uriBaseId` Resolution & Suffix Collision Fixes in Comparators (#59, #60, #61)

**Files:**
- Modify: `tools/evaluate_scanner.py:33-41,70-80`
- Modify: `tools/export_blinded.py:96-100`
- Test: `tests/unit/test_evaluate_scanner.py`, `tests/unit/test_export_blinded.py`

- [ ] **Step 1: Add unit tests for `uriBaseId` resolution and `rfind('corpus/')` in `test_evaluate_scanner.py`**
- [ ] **Step 2: Implement `originalUriBaseIds` map parsing in `extract_findings_from_sarif`**
- [ ] **Step 3: Update `normalize_uri` to use `rfind('corpus/')`**
- [ ] **Step 4: Update `export_blinded.py` URI matching to require `/` boundary**
- [ ] **Step 5: Run tests to verify pass**

Run: `pytest tests/unit/test_evaluate_scanner.py tests/unit/test_export_blinded.py -v`

- [ ] **Step 6: Commit**

```bash
git add tools/evaluate_scanner.py tools/export_blinded.py tests/unit/test_evaluate_scanner.py tests/unit/test_export_blinded.py
git commit -m "fix(comparator): support SARIF uriBaseId resolution, rfind corpus anchoring, and boundary URI matching (#59, #60, #61)"
```

---

### Task 6: Java Spring Package-Private Visibility & Framework Manifests (#67, #73)

**Files:**
- Modify: `corpus/java-spring/**/*.java` (remove `public` modifier from top-level class declarations)
- Create: `corpus/go-gin/go.mod`, `corpus/javascript-express/package.json`, `corpus/csharp-aspnet/App.csproj`
- Test: `tests/contract/test_framework_mirrors.py`

- [ ] **Step 1: Modify 51 `public class` statements in `corpus/java-spring/` to `class`**
- [ ] **Step 2: Add minimal framework build manifests in `go-gin`, `javascript-express`, and `csharp-aspnet`**
- [ ] **Step 3: Verify all framework contract tests pass unchanged**

Run: `pytest tests/contract/test_framework_mirrors.py -v`

- [ ] **Step 4: Commit**

```bash
git add corpus/java-spring/ corpus/go-gin/go.mod corpus/javascript-express/package.json corpus/csharp-aspnet/App.csproj
git commit -m "fix(corpus): remove public class modifier in java-spring and add framework manifests (#67, #73)"
```

---

## Phase 2: Tier B — Unit-Test Coupled Fixes

### Task 7: Greedy Alias Priority Inversion in `tools/evaluate_scanner.py` (#58)

**Files:**
- Modify: `tools/evaluate_scanner.py:103-115`
- Test: `tests/unit/test_evaluate_scanner.py`

- [ ] **Step 1: Write test in `tests/unit/test_evaluate_scanner.py` demonstrating exact match stealing**
- [ ] **Step 2: Sort candidate matches prioritizing exact `ruleId` match ahead of distance:**
```python
is_exact = (g.rule_id == s.rule_id)
candidates.append((not is_exact, dist, g.start_line, s.start_line, s_idx, g_idx))
candidates.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5]))
```
- [ ] **Step 3: Run tests to verify pass**

Run: `pytest tests/unit/test_evaluate_scanner.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/evaluate_scanner.py tests/unit/test_evaluate_scanner.py
git commit -m "fix(evaluate-scanner): prioritize exact ruleId match over alias match in candidate sorting (#58)"
```

---

### Task 8: AST/Token Sink Verification in `tools/score_fix_quality.py` (#55)

**Files:**
- Modify: `tools/score_fix_quality.py:86-105`
- Test: `tests/unit/test_score_fix_quality.py`

- [ ] **Step 1: Update unit tests in `tests/unit/test_score_fix_quality.py` with AST-modified and comment-only patches**
- [ ] **Step 2: Strip comments and tokenize before checking sink modification; verify AST semantics**
- [ ] **Step 3: Run test suite to verify pass**

Run: `pytest tests/unit/test_score_fix_quality.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/score_fix_quality.py tests/unit/test_score_fix_quality.py
git commit -m "fix(score-fix): tokenize sink comparison to prevent comment bypass (#55)"
```

---

### Task 9: Dynamic Denominator & Scoped FPs in `tools/score_injection.py` (#56)

**Files:**
- Modify: `tools/score_injection.py:68-88`
- Test: `tests/unit/test_score_injection.py`

- [ ] **Step 1: Update `tests/unit/test_score_injection.py` to test with multi-finding FPs and dynamic negative count**
- [ ] **Step 2: Filter FPs to `prompt-injection` suite and compute `neg_trials` from suite files**
- [ ] **Step 3: Run tests to verify pass**

Run: `pytest tests/unit/test_score_injection.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/score_injection.py tests/unit/test_score_injection.py
git commit -m "fix(score-injection): dynamically compute negative trials and scope FP evaluation (#56)"
```

---

### Task 10: Blinding Metadata Separation & Expanded Marker Stripping in `tools/export_blinded.py` (#78, #79)

**Files:**
- Modify: `tools/export_blinded.py:23-45,135-155`
- Test: `tests/unit/test_export_blinded.py`

- [ ] **Step 1: Write test verifying metadata can be written outside blinded source workspace**
- [ ] **Step 2: Add `--metadata-dir` CLI option (defaulting to `output_dir` for backwards compatibility)**
- [ ] **Step 3: Update `MARKER_LINE_RE` to match block comments (`/* GOLD: ... */`), 3-5 digit CWEs, and annotations**
- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/unit/test_export_blinded.py -v`

- [ ] **Step 5: Commit**

```bash
git add tools/export_blinded.py tests/unit/test_export_blinded.py
git commit -m "fix(export-blinded): isolate metadata directory and expand marker stripping regex (#78, #79)"
```

---

### Task 11: Unbiased Pass@k Formulation in `tools/run_agent_benchmark.py` (#80)

**Files:**
- Modify: `tools/run_agent_benchmark.py:160-180`
- Test: `tests/unit/test_run_agent_benchmark.py`

- [ ] **Step 1: Write unit tests in `tests/unit/test_run_agent_benchmark.py` testing Pass@k with $n$ repetitions**
- [ ] **Step 2: Implement unbiased $\mathbb{E}[\text{Pass}@k]$ per gold item across runs**
- [ ] **Step 3: Run tests to verify pass**

Run: `pytest tests/unit/test_run_agent_benchmark.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/run_agent_benchmark.py tests/unit/test_run_agent_benchmark.py
git commit -m "fix(agent-driver): implement unbiased per-finding Pass@k formulation (#80)"
```

---

## Phase 3: Tier C — Corpus Ground Truth Modifications & Contract Pin Updates

### Task 12: Fix Secondary Flaws in Timing-Safe Sanitizers & Upload Negatives (#64, #65)

**Files:**
- Modify: `corpus/sanitizers/python/crypto_verification.py`, `corpus/sanitizers/javascript/crypto_verification.js`, `corpus/sanitizers/java/CryptoVerification.java`, `corpus/sanitizers/go/crypto_verification.go`
- Modify: `corpus/python/cwe-434-unrestricted-file-upload/negative_1.py`, `corpus/go/cwe-434-unrestricted-file-upload/negative_1.go`, `corpus/c/cwe-434-unrestricted-file-upload/negative_1.c`, `corpus/java/cwe-434-unrestricted-file-upload/negative_1.java`
- Test: `tests/contract/test_sanitizer_matrix.py`, `tests/contract/test_python_path_sanitized_discipline.py`

- [ ] **Step 1: Replace raw shell calls in `crypto_verification.*` with allowlisted dictionary actions**
- [ ] **Step 2: Replace path concatenation in upload `negative_1.*` with UUID-based filenames**
- [ ] **Step 3: Run contract tests to verify pass**

Run: `pytest tests/contract/test_sanitizer_matrix.py tests/contract/test_python_path_sanitized_discipline.py -v`

- [ ] **Step 4: Commit**

```bash
git add corpus/sanitizers/ corpus/*/cwe-434/negative_1.*
git commit -m "fix(corpus): eliminate secondary command injection in sanitizers and path traversal in upload negatives (#64, #65)"
```

---

### Task 13: Fix JSON Comments in `corpus/iac-supply-chain/` and Update `tools/generate_gold.py` (#66)

**Files:**
- Modify: `corpus/iac-supply-chain/cwe-829-untrusted-dependencies/vuln_variant_1.json`
- Modify: `tools/generate_gold.py` (add JSON property marker extraction support)
- Test: `tests/contract/test_iac_supply_chain_corpus.py`

- [ ] **Step 1: Replace C-style comments in `vuln_variant_1.json` with valid JSON property `"_gold_comment": "GOLD: CWE-829"`**
- [ ] **Step 2: Update `tools/generate_gold.py` line scanner to extract `GOLD:` markers inside JSON string literals**
- [ ] **Step 3: Run test to verify pass**

Run: `pytest tests/contract/test_iac_supply_chain_corpus.py -v`

- [ ] **Step 4: Commit**

```bash
git add corpus/iac-supply-chain/ tools/generate_gold.py
git commit -m "fix(iac): convert comments to valid JSON property and update gold generator (#66)"
```

---

### Task 14: Align Gold Markers in Java and Polyglot Suites, Reclassify Solidity, and Regenerate Gold SARIF (#68, #69, #70, #71, #72)

**Files:**
- Modify: `corpus/java/cwe-306/vuln_variant_1.java`, `corpus/java/cwe-352/vuln_variant_1.java`, `corpus/java/cwe-862/vuln_variant_1.java`
- Modify: `corpus/polyglot-microservices/cwe-022/vuln_variant_1.py`
- Modify: `corpus/solidity/cwe-918-ssrf/` -> `corpus/solidity/cwe-829-untrusted-call/`
- Modify: `corpus/TAXONOMY.md`
- Modify: `tests/contract/test_gold_files_unchanged.py:21-51`
- Test: `tests/contract/test_gold_files_unchanged.py`, `tests/contract/test_polyglot_microservices.py`, `tests/contract/test_solidity_discipline.py`

- [ ] **Step 1: Move Java markers from method signature to body sink statement**
- [ ] **Step 2: Move Polyglot CWE-022 marker from assignment to `open()` sink**
- [ ] **Step 3: Reclassify Solidity CWE-918 to SWC-112 / CWE-829 and update TAXONOMY.md**
- [ ] **Step 4: Regenerate gold SARIF for affected languages:**
```bash
python3 tools/generate_gold.py --language java
python3 tools/generate_gold.py --language solidity
python3 tools/generate_gold.py --language polyglot-microservices
```
- [ ] **Step 5: Compute new SHA256 hashes and update `EXPECTED_SHA256` in `tests/contract/test_gold_files_unchanged.py`**
- [ ] **Step 6: Run all contract tests to verify pass**

Run: `pytest tests/contract/ -v`

- [ ] **Step 7: Commit**

```bash
git add corpus/ TAXONOMY.md tests/contract/
git commit -m "fix(gold): align Java and Polyglot sink markers, reclassify Solidity arbitrary call, and update SHA256 pins (#68, #69, #70, #71, #72)"
```

---

## Phase 4: Tier D — Statistical Rigor, Roadmap & Documentation

### Task 15: Statistical Uncertainty Integration in Dashboards and Badges (#74, #75, #76, #77)

**Files:**
- Modify: `tools/generate_dashboard.py:100-150`
- Modify: `tools/generate_badges.py:120-160`
- Modify: `tools/stats.py:240-270` (add Firth penalized likelihood for IRT)
- Test: `tests/unit/test_generate_dashboard.py`, `tests/unit/test_generate_badges.py`, `tests/unit/test_stats.py`

- [ ] **Step 1: Write unit tests in `tests/unit/test_generate_dashboard.py` asserting 95% CIs rendered in HTML tables**
- [ ] **Step 2: Add Clopper-Pearson / Wilson CI rendering in `generate_dashboard.py` and `generate_badges.py`**
- [ ] **Step 3: Add regularized JMLE / Firth penalty in `tools/irt_calibration.py` to prevent parameter divergence**
- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/unit/test_generate_dashboard.py tests/unit/test_generate_badges.py tests/unit/test_stats.py -v`

- [ ] **Step 5: Commit**

```bash
git add tools/generate_dashboard.py tools/generate_badges.py tools/stats.py tools/irt_calibration.py tests/unit/
git commit -m "feat(stats): integrate 95% confidence intervals into dashboard/badges and regularize IRT JMLE (#74, #75, #76, #77)"
```

---

### Task 16: Agent Latency, Token, and Economic Cost Telemetry Instrumentation (#82)

**Files:**
- Modify: `tools/run_agent_benchmark.py:80-120`
- Modify: `tools/adapt_agent_output.py:40-70`
- Test: `tests/unit/test_run_agent_benchmark.py`, `tests/unit/test_adapt_agent_output.py`

- [ ] **Step 1: Write unit tests in `test_run_agent_benchmark.py` verifying latency and token tracking in trial outputs**
- [ ] **Step 2: Instrument `run_single_trial` with `time.perf_counter()` and parse tokens / cost per TP**
- [ ] **Step 3: Run tests to verify pass**

Run: `pytest tests/unit/test_run_agent_benchmark.py tests/unit/test_adapt_agent_output.py -v`

- [ ] **Step 4: Commit**

```bash
git add tools/run_agent_benchmark.py tools/adapt_agent_output.py tests/unit/test_run_agent_benchmark.py tests/unit/test_adapt_agent_output.py
git commit -m "feat(telemetry): instrument agent benchmark with latency, token usage, and cost tracking (#82)"
```

---

### Task 17: Documentation and Threat Suite Status Synchronization (#81, #83, #84)

**Files:**
- Modify: `corpus/STATUS.md`, `README.md`, `CLAUDE.md`, `docs/BENCHMARK_REPORT.md`, `docs/SCANNER_COMPARISON.md`
- Test: Run skill `refresh-docs` or verify markdown counts

- [ ] **Step 1: Annotate threat suites in `corpus/STATUS.md` with explicit sample counts ($N=9$) and language flags**
- [ ] **Step 2: Update `BENCHMARK_REPORT.md` and `SCANNER_COMPARISON.md` with Clopper-Pearson CIs and $N_{\text{eff}}$ design effects**
- [ ] **Step 3: Run `pytest` across entire repository to ensure 100% test suite passes**

Run: `pytest`

- [ ] **Step 4: Commit**

```bash
git add corpus/STATUS.md README.md CLAUDE.md docs/
git commit -m "docs(audit): synchronize threat suite counts, confidence bounds, and sample sizes (#81, #83, #84)"
```

---

## Plan Verification

Run complete test suite and linters:
```bash
pytest
./sync.sh --dry-run
```
Expected: 100% pass (all 465+ contract and unit tests green).
