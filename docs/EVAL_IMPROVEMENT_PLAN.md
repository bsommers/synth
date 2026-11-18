# Synth Evaluation & Corpus Improvement Plan

**Date:** 2026-11-18  
**Grounded In:** [`results_report_metrics.json`](../../test-framework/eval/results/results_report_metrics.json), [`results_report.md`](../../test-framework/reports/results_report.md), [`synth_ingest.py`](../../test-framework/eval/datasets/synth_ingest.py), [`synth_python.jsonl`](../../test-framework/eval/datasets/splits/synth_python.jsonl), and `synth/corpus/`  
**Scope:** Concrete, prioritized improvements to `synth` corpus structure, gold metadata, and the `synth` $\leftrightarrow$ `test-framework/eval` ingestion/perturbation pipeline.

---

## 1. Executive Summary & Observed Diagnostic Baseline

The 2026-11-18 evaluation on `synth_python.jsonl` (`304` records: `176` positive / `128` negative, single seed `42`) confirms that inter-procedural call-graph analysis materially improves detection over an AST/regex baseline, while simultaneously exposing five structural blind spots in how `synth` represents real-world code and how `test-framework/eval` ingests and perturbs `synth` samples.

### Observed Clean & Perturbed Metrics (`synth_python.jsonl`, seed `42`)

| Run (`model / ablation / perturbation`) | MCC (95% CI) | PR-AUC | F1 | FPR | Line IoU | Line Hit Rate | ΔMCC vs Clean |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `flowscope / none / none` | **0.521** `[0.433, 0.612]` | 0.770 | 0.752 | 0.141 (`18/128`) | 0.597 | 0.602 (`106/176`) | — |
| `flowscope / ablate_comments / none` | **0.521** `[0.433, 0.612]` | 0.770 | 0.752 | 0.141 | 0.597 | 0.602 | `0.000` |
| `flowscope / ablate_call_graph / none` | **0.366** `[0.276, 0.467]` | 0.702 | 0.612 | 0.133 (`17/128`) | 0.438 | 0.443 | `-0.155` |
| `flowscope / none / rename` | **0.462** `[0.366, 0.551]` | 0.746 | 0.678 | 0.102 (`13/128`) | 0.494 | 0.500 | **-0.059** |
| `flowscope / none / strip_comments` | **0.521** `[0.433, 0.612]` | 0.770 | 0.752 | 0.141 | **0.438** | 0.443 (`78/176`) | `0.000` |
| `flowscope / none / dead_code` | **0.521** `[0.433, 0.612]` | 0.770 | 0.752 | 0.141 | **0.011** | 0.011 (`2/176`) | `0.000` |
| `baseline / none / none` | **0.323** `[0.237, 0.414]` | 0.736 | 0.525 | 0.094 (`12/128`) | 0.349 | 0.352 | — |

### What These Results Mean for `synth`

1. **Measurement artifacts mask true localization & cross-file behavior (`P0`):**
   - `dead_code` drops `flowscope (none)` Line IoU from `0.597` to `0.011` (`2/176` hits) and `strip_comments` drops it to `0.438` (`78/176` hits) despite **zero** change in MCC (`0.521`), because `PerturbationSuite.perturb_record` transforms `code` without remapping `vulnerable_lines`.
   - `synth_ingest.py` handles `vuln_crossfile_\d+` (aggregating companions into `context.callers` for `20` Python records) but **misses `negative_crossfile_\d+`**, emitting all `14` files across `7` `negative_crossfile_1` directories as isolated `label=0` records with empty `callers`. Furthermore, `FlowScopeRunner.predict_one` ignores `context.callers` completely and only writes the single sink file to disk.
2. **Corpus size/complexity distribution does not represent real functions (`P1`):**
   - `>100` LOC bucket has **`0 (0/0)`** samples (`N/A`); `25-100` LOC has only **`3 (0/3)`** negatives (`0` positives, `MCC = 0.000`); **`301/304` (99.0%)** of `synth_python.jsonl` sits in `<25` LOC (min `3`, median `11`, max `28` LOC). Even across all `1,842` records in `synth_all.jsonl`, max LOC is `44` and `>100` LOC is `0`.
3. **Class balance (`57.9%` positive) hides production false-positive collapse (`P1`):**
   - `synth_python.jsonl` has `176` positive / `128` negative (`57.9%` positive) vs. real-world `1%–5%` prevalence (`results_report.md` §1). At the observed `flowscope (none)` `14.1%` FPR (`18/128`) and `66.5%` recall (`117/176`), `86.7%` precision on `synth_python.jsonl` would drop to roughly `4.5%–19.8%` precision at `1%–5%` prevalence.
4. **CWE distribution is heavily skewed toward 8 injection/flow CWEs while 18/26 CWEs are underpowered (`P1`):**
   - Eight CWEs (`CWE-089`, `079`, `078`, `022`, `918`, `502`, `094`, `020`) plus `CWE-434` comprise `224/304` (`73.7%`) of `synth_python.jsonl`, whereas **18 of 26 CWEs have `n < 10`** (`n = 3..9`), yielding `0.000` or `-0.333` MCC across 14 slices (`CWE-269`, `276`, `287`, `306`, `338`, `347`, `352`, `362`, `367`, `601`, `611`, `776`, `862`, `863`).
   - Meanwhile, `corpus/sanitizers/` (`24` defensive guard files across Python/JS/Java/Go) lacks `gold.sarif.json` and is excluded from ingestion.
5. **Identifier-rename fragility and unexercised perturbations/seeds (`P2`):**
   - `rename` causes `ΔMCC = -0.059` (`0.521 -> 0.462`) on `flowscope (none)`, flipping `25` predictions (`20` in `CWE-089`, `3` in `CWE-347`, `1` in `CWE-798`). Two implemented perturbations (`invert_control_flow`, `wrap_adversarial`), multi-seed runs (`42,43,44`), and non-Python languages in `synth_all.jsonl` remain unmeasured.

---

## 2. Prioritized Improvement Plan

### P0 — Fix Measurement Integrity & Ingestion Fidelity (Immediate)

#### P0.1 Fix `negative_crossfile_*` Companion Handling in `synth_ingest.py`
- **Observed Evidence:**
  - `synth_ingest.py` (`VULN_CROSSFILE_DIR_RE = re.compile(r"^vuln_crossfile_\d+$")`, line 23) collapses `20` `vuln_crossfile_*` Python sink files with their callers, but omits `negative_crossfile_*` directories (`14` files across `7` pairs in `concurrency-toctou`, `crypto-jwt-ssrf`, `stored-injection`, `xxe-deserialization`).
  - Evaluating `http_client.py` alone in `corpus/crypto-jwt-ssrf/cwe-918-ssrf-bypass/negative_crossfile_1/` (which executes `urllib.request.urlopen(url)` while its caller `url_builder.py` enforces `ALLOWED_HOSTS`) produced a false positive (`y_pred=1`). Both `checker.py` and `writer.py` in `corpus/concurrency-toctou/cwe-367-toctou-filesystem/negative_crossfile_1/` were also emitted separately and flagged (`y_pred=1`), inflating `CWE-367` FPR to `1.000` (`4/4` negatives flagged).
- **Concrete Actions:**
  1. Update `synth_ingest.py` so `CROSSFILE_DIR_RE` matches both `^vuln_crossfile_\d+$` and `^negative_crossfile_\d+$`.
  2. For `negative_crossfile_*` directories, emit **one** logical `label=0` record anchored on the sink/consumer file (deterministic selection via a per-directory manifest or heuristic matching the `vuln_crossfile_*` sink filename), with companion caller files attached rather than emitted as orphaned `label=0` sinkless/callerless records.
  3. Preserve **companion relative filenames** in `context` (e.g., `"companion_files": [{"path": "url_builder.py", "code": "..."}]` alongside `"callers"` for backward compatibility) so cross-file imports (`from url_builder import ...` / `from http_client import ...`) can be reconstructed on disk.
- **Verification Gate:** Re-run `synth_ingest.py` and verify `negative_crossfile_1` emits `1` record per directory (`7` Python records instead of `14`), `total_records` remains deterministic, and `CWE-918` / `CWE-367` FPs from orphaned `negative_crossfile_*` sink helpers drop to `0`.

#### P0.2 Materialize Cross-File Companions in Evaluation Runners
- **Observed Evidence:**
  - `FlowScopeRunner.predict_one` (`test-framework/eval/runners/flowscope_runner.py`, lines 123–125) writes only `target_file = Path(temp_dir) / filename` (`sample["code"]`) and ignores `sample["context"]["callers"]`.
  - Consequently, `4/20` `vuln_crossfile_*` Python positives (`async-python/cwe-078`, `stored-injection/cwe-079`, `stored-injection/cwe-089`, `xxe-deserialization/cwe-611`) were missed (`y_pred=0`), and `16/20` only fired because single-file rules flagged bare sink parameters—meaning cross-file taint propagation itself was never actually tested.
- **Concrete Actions:**
  1. In `FlowScopeRunner.predict_one` (and `BaselineRunner` where applicable), materialize every entry of `context["companion_files"]` (or fallback `context["callers"]`) inside `temp_dir` before scanning, while attributing `flagged_lines` on the primary `file_path` (or recording cross-file trace coverage separately).
  2. Apply `PerturbationSuite` consistently across both primary `code` and companion files (preserving exported symbol names across module boundaries during `rename`!).
- **Verification Gate:** Add a unit test in `test-framework` verifying `FlowScopeRunner` writes companion modules to `temp_dir` and resolves `from <companion> import <fn>` across files for both `vuln_crossfile_*` and `negative_crossfile_*`.

#### P0.3 Track CST Line-Offset Remapping in `PerturbationSuite` for Line-Shifting Transforms
- **Observed Evidence:**
  - `flowscope (none)` line localization degrades from `0.597` IoU (`106/176` hits) on clean code to `0.438` (`78/176` hits) under `strip_comments` and `0.011` (`2/176` hits) under `dead_code`, even though `MCC` (`0.521`) is completely invariant (`ΔMCC = 0.0`).
  - `transforms.py` (`strip_comments`, `inject_dead_code`, `invert_control_flow`, `wrap_adversarial`) alters line counts (e.g., removing docstring lines or inserting `if False:\n    _noop = 0` at function entry), while `PerturbationSuite.perturb_record` (`base.py`, lines 136–142) leaves `out["vulnerable_lines"]` unadjusted.
- **Concrete Actions:**
  1. Extend `transforms.py` and `PerturbationSuite.perturb_record` to return/apply an `old_line -> new_line` mapping (leveraging Tree-sitter node byte/row spans before and after edits) so `out["vulnerable_lines"]` tracks the exact shifted sink lines.
  2. Align `strip_comments` optionally with `synth/tools/export_blinded.py` (`strip_markers_from_source` line-preserving blanking) or clearly distinguish line-preserving comment blanking from line-shifting transforms in localization reports.
- **Verification Gate:** Under `dead_code` and `strip_comments` on `flowscope (none)`, `Line IoU` and `Line Hit Rate` should match clean `0.597` / `0.602` within `±0.02` (any remaining diff reflecting genuine scanner sensitivity rather than stale ground-truth line numbers).

---

### P1 — Close Corpus Structural, Imbalance, and Statistical Power Gaps

#### P1.1 Populate the `25-100` and `>100` LOC Buckets in `synth/corpus/`
- **Observed Evidence:**
  - `results_report_metrics.json` `by_line_count`: `<25` LOC = `301 (176 pos / 125 neg)`, `25-100` LOC = `3 (0 pos / 3 neg)`, `>100` LOC = **`0 (0/0)`**.
  - Median function/file size in `synth_python.jsonl` is `11` LOC (max `28` LOC). Even in `synth_all.jsonl`, max LOC is `44` (`1,694` `<25`, `148` `25-100`, `0` `>100`).
- **Concrete Actions:**
  1. Add a dedicated **long-context / realistic-function suite** (e.g., `corpus/long-context/` or `long_*` variants within core suites and `python-flask`/`async-python`), targeting **at least 30 positive + 30 negative samples in `25-100` LOC** and **at least 20 positive + 20 negative samples in `>100` LOC** for Python first, then JS/TS/Go/Java.
  2. Ensure `>100` LOC samples are **structurally realistic** (multi-step request parsing, configuration/logging boilerplate, validation helpers, branching business logic, early returns, and multi-hop dataflow spanning 40–120 lines between source and sink—not padded comment blocks or dead code).
  3. Note a schema distinction: `run_eval.py` (`_enrich_prediction`, lines 154–156) currently computes `line_count` across the whole `code` string (`len(code.splitlines())`). When a sample has helper functions, record both `file_loc` and `enclosing_function_loc` so `by_line_count` accurately measures intra- vs. inter-function length.
- **Verification Gate:** Re-ingest `synth_python.jsonl` and confirm `by_line_count` has `n_pos >= 20, n_neg >= 20` in both `25-100` and `>100` LOC buckets, removing all `N/A` cells in Figure 5 / Table `By Function Line-Count Bucket`.

#### P1.2 Introduce Realistic Class-Imbalanced Evaluation Splits (`1%–5%` Positive Rate) & App-Scale Negatives
- **Observed Evidence:**
  - `synth_python.jsonl` has a **57.9% positive rate** (`176/304`), and `synth_all.jsonl` has a **58.8% positive rate** (`1,084/1,842`).
  - `flowscope (none)` exhibits `FPR = 0.141` (`18/128`), and `baseline (none)` exhibits `FPR = 0.094` (`12/128`). On the balanced split, FlowScope precision looks high (`86.7%`), obscuring how an `0.141` FPR behaves at `1%–5%` positive prevalence.
  - Meanwhile, `synth/corpus/sanitizers/` (`24` defensive files, no `gold.sarif.json`) and `synth/apps/runnable_app/` (`app.py`, `auth.py`, `database.py`, `handlers.py`) are not ingested into the eval splits.
- **Concrete Actions:**
  1. Generate `gold.sarif.json` (zero-finding SARIF) for `corpus/sanitizers/` (Python, Go, Java, JS) so `synth_ingest.py` ingests those `24` defensive negative fixtures (`+6` Python negatives immediately).
  2. Add a **benign realistic Python application/utility negative pool** in `synth` (e.g., `corpus/benign-realworld/` or expanded `apps/` modules covering ORM queries, Pydantic validation, `subprocess.run([...], shell=False)`, `pathlib` safe joins, Jinja2 autoescaping, `yaml.safe_load`, parameterized HTTP clients, and non-security business logic) to supply **1,500–3,000+ clean negative functions**.
  3. Add a deterministic **imbalanced split generator** (`synth_python_imbalanced_2pct.jsonl` and `synth_python_imbalanced_5pct.jsonl`, stratified by CWE and suite across seeds `42,43,44`) in `synth_ingest.py` / `synth/tools/` so scanners are routinely benchmarked at realistic `1%–5%` positive prevalence alongside the balanced diagnostic split.
- **Verification Gate:** Evaluate `flowscope` and `baseline` on `synth_python_imbalanced_5pct.jsonl` (and `2pct`); track **PR-AUC**, **FPR**, **Recall@5 / Recall@10**, and **Precision at 5% prevalence** as primary release gates.

#### P1.3 Close Statistical Power & Coverage Deficits on the 18 Underpowered / Zero-MCC CWE Slices
- **Observed Evidence:**
  - In `synth_python.jsonl`, **18 of 26 CWEs have `n < 10`** (`n=3..9`), far below `synth/docs/CORPUS_EXPANSION_PLAN.md`'s target of `n_vuln >= 39, n_safe >= 39`.
  - **14 CWEs produced `MCC <= 0.000`** for `flowscope (none)`:
    - High-FP / inverted slices: `CWE-347` (`n=6, MCC=-0.333, FPR=0.667`), `CWE-276` (`n=4, MCC=0.000, FPR=1.000`), `CWE-367` (`n=7, MCC=0.000, FPR=1.000`).
    - Zero-detection (`F1=0.000, FPR=0.000`) slices: `CWE-269` (`4`), `CWE-287` (`4`), `CWE-306` (`3`), `CWE-338` (`4`), `CWE-352` (`7`), `CWE-362` (`4`), `CWE-601` (`4`), `CWE-611` (`7`), `CWE-776` (`4`), `CWE-862` (`3`), `CWE-863` (`3`).
    - Weak partial slices: `CWE-327` (`n=9, MCC=0.395`), `CWE-434` (`n=11, MCC=0.467`), `CWE-089` (`n=37, MCC=0.500, FPR=0.231`).
- **Concrete Actions:**
  1. **Triage zero-MCC slices into "corpus bug/underpowered" vs. "genuine scanner rule gap"**:
     - For `CWE-367` (`concurrency-toctou`), fixing `negative_crossfile_1` ingestion (P0.1) removes artificial FPs before judging scanner precision.
     - For `CWE-611`, `CWE-776`, `CWE-601`, `CWE-352`, `CWE-347`, `CWE-269`, `CWE-276`, `CWE-287`, `CWE-306`, `CWE-338`, `CWE-362`, `CWE-862`, `CWE-863`: expand Python samples from `n=3..7` to **at least `n >= 20` (`10+ pos / 10+ neg`)** per slice immediately (and `n >= 39` per `CORPUS_EXPANSION_PLAN.md` Phase 3) across diverse frameworks (`Flask`, `FastAPI`, `Django`, `lxml`/`defusedxml`, `PyJWT`, `cryptography`, `asyncio`).
  2. **Add paired hard negatives for `CWE-022` (`FPR=0.273`), `CWE-918` (`FPR=0.250`), `CWE-089` (`FPR=0.231`), and `CWE-434` (`FPR=0.200`)**:
     - Audit the `18` FPs in `flowscope (none)` to distinguish missing sanitizer models (e.g., `sanitizer-bypass` flawless guards, parameterized queries, `ALLOWED_HOSTS` checks) from ambiguous `synth` negative idioms, and add structurally paired hard-negative twins (varying sanitizer placement: early guard, helper wrapper, type coercion).
- **Verification Gate:** Zero CWE slices in `synth_python.jsonl` have `n < 10`; Wilson 95% CI half-width on every Python CWE slice drops below `±0.25` (and `≤ ±0.15` for Phase-3 target CWEs).

---

### P2 — Harden Semantic Robustness, Confidence Calibration & Multi-Language Coverage

#### P2.1 Add Identifier-Rename & Adversarial Perturbation Stress Cases Directly into `synth`
- **Observed Evidence:**
  - `flowscope (none)` loses **`-0.059` MCC** (`0.521 -> 0.462`, F1 `0.752 -> 0.678`) under `rename` perturbation (`25` flipped samples: `20` in `CWE-089`, `3` in `CWE-347`, `1` in `CWE-798`).
  - Meanwhile, `flowscope (ablate_call_graph)` drops `-0.155` MCC cleanly and loses statistical significance over `baseline (none)` (`p = 0.1983`).
  - `invert_control_flow` and `wrap_adversarial` exist in `PerturbationSuite` but were **not executed** in the 2026-11-18 report, and `PerturbationSuite` throws `ValueError` for every non-Python language in `synth_all.jsonl` (`1,538` non-Python records across `19` languages/formats).
- **Concrete Actions:**
  1. **Expand `corpus/adversarial/`** (currently only `9` Python files across `3` CWEs: `022`, `078`, `089`) to cover all core Python taint & crypto CWEs (`CWE-079`, `094`, `347`, `434`, `502`, `798`, `918`) with non-semantic variable names (`payload_a`, `x1`, `ctx_buf`), wrapper passthrough helpers (`_pass`), and inverted guard clauses (`if not safe: raise` vs `if safe: ... else: ...`).
  2. **Report per-CWE `ΔMCC` under `rename`, `invert_control_flow`, and `wrap_adversarial`** across multiple RNG seeds (`--seeds 42,43,44`) so regressions like `CWE-089`'s 20-sample rename collapse are surfaced per slice rather than hidden in aggregate `ΔMCC`.
  3. **Extend `PerturbationSuite` (`renamer.py`, `transforms.py`) beyond Python** to the primary `synth_all.jsonl` languages (`javascript`, `typescript`, `go`, `java`, `csharp`) using their existing `tree-sitter-*` grammars.
- **Verification Gate:** Run `run_eval.py --perturbations none,rename,strip_comments,dead_code,invert_control_flow,wrap_adversarial --seeds 42,43,44` on `synth_python.jsonl`; track per-CWE `ΔMCC` (target `|ΔMCC| <= 0.02` on semantic-preserving transforms).

#### P2.2 Enable Continuous Confidence Calibration & Non-Binary Threshold Sweeps
- **Observed Evidence:**
  - `results_report.md` Figure 2 & Threshold Sweep table (`0.1` to `0.9`) are completely flat for `flowscope` (`MCC = 0.521`, `FPR = 0.141`, `Precision = 0.867`, `Recall = 0.665` at every threshold) because `FlowScopeRunner` (`flowscope_runner.py`, line 164) outputs `y_prob = 1.0 if has_finding else 0.0`.
  - Flat binary probabilities also distort `Recall@5` (`0.365` for `flowscope` vs `0.387` for `baseline`, which exposes multi-tier confidences) because ties at `1.0` are ordered arbitrarily rather than by risk/path confidence.
- **Concrete Actions:**
  1. Have `FlowScopeRunner` map SARIF `level` (`error`/`warning`/`note`), `rank`, rule confidence metadata, or `codeFlows` completeness to graded `y_prob` scores in `(0, 1]` instead of binary `{0.0, 1.0}` (and preserve tie-breaking stability across runs).
  2. Include `synth` ranking metrics (`PR-AUC`, `Recall@5`, `Recall@10`) on the `1%–5%` imbalanced splits (P1.2) once continuous scores are emitted, so triage queue ordering can be evaluated meaningfully.
- **Verification Gate:** Threshold sweep `[0.1..0.9]` produces non-constant Precision/Recall/FPR trade-off points and measurable `Recall@5` separation over `baseline`.

#### P2.3 Ingest & Evaluate Multi-Language `synth_all.jsonl` Splits
- **Observed Evidence:**
  - `synth_ingest.py` already builds `synth_all.jsonl` (`1,842` records, `1,084` pos / `758` neg across `36` CWEs and `20` languages/formats, including `91` `vuln_crossfile_*` records), yet only `synth_python.jsonl` (`304` records, `16.5%` of `synth_all`) has been evaluated.
- **Concrete Actions:**
  1. Verify `FlowScopeRunner` language/rules-dir routing (`_build_env` currently only sets `FLOWSCOPE_RULES_DIR` for Python, lines 101–105) for JS/TS/Go/Java/Rust/C/C++.
  2. Run `run_eval.py` across language-specific splits (`synth_js.jsonl`, `synth_ts.jsonl`, `synth_go.jsonl`, `synth_java.jsonl`) derived from `synth_all.jsonl` after fixing `negative_crossfile_*` ingestion (P0.1).
- **Verification Gate:** Reproducible multi-language `results_report_metrics.json` covering Python + at least 2 additional `synth` languages with valid `by_cwe` and `by_line_count` tables.

---

## 3. Execution Sequence & Summary Checklist

| Priority | Work Item | Primary Files | Measurable Exit Criterion |
| :---: | :--- | :--- | :--- |
| **P0.1** | Group `negative_crossfile_*` directories & retain companion filenames | `test-framework/eval/datasets/synth_ingest.py` | `7` grouped Python `negative_crossfile_1` records (`0` orphaned sink helpers) |
| **P0.2** | Materialize companion files in runner `temp_dir` | `test-framework/eval/runners/flowscope_runner.py` | Cross-file imports resolve on disk for all `20` `vuln_crossfile_*` + `7` `negative_crossfile_*` Python cases |
| **P0.3** | CST line-offset remapping for `dead_code` / `strip_comments` / `invert_control_flow` / `wrap_adversarial` | `test-framework/eval/perturbations/transforms.py`, `base.py` | `dead_code` & `strip_comments` `Line IoU` matches clean `0.597 ± 0.02` |
| **P1.1** | Add realistic `25-100` LOC & `>100` LOC suites + enclosing-function LOC tracking | `synth/corpus/long-context/` (new), `test-framework/eval/run_eval.py` | `>= 30 pos / 30 neg` in `25-100` LOC; `>= 20 pos / 20 neg` in `>100` LOC |
| **P1.2** | Generate `gold.sarif.json` for `corpus/sanitizers/` + add benign pool & `1%–5%` imbalanced splits | `synth/corpus/sanitizers/`, `synth/corpus/benign-realworld/` (new), `synth_ingest.py` | Reproducible `1%–5%` positive splits (`>= 1,500` negatives) + calibrated FPR/precision |
| **P1.3** | Expand `18` underpowered Python CWEs (`n<10`) to `n >= 20` (target `n >= 39` each side) + hard negatives | `synth/corpus/{python,crypto-jwt-ssrf,concurrency-toctou,xxe-deserialization,sanitizer-bypass}/` | `0` Python CWE slices with `n < 10`; `CWE-347/276/367` FPs triaged & fixed |
| **P2.1** | Expand `corpus/adversarial/`, run full 6-perturbation × 3-seed matrix (`42,43,44`), add JS/TS/Go perturbations | `synth/corpus/adversarial/`, `test-framework/eval/perturbations/` | `std` reported across 3 seeds; per-CWE rename `ΔMCC` tracked (`CWE-089` root-caused) |
| **P2.2** | Map SARIF metadata to continuous `y_prob` in `FlowScopeRunner` | `test-framework/eval/runners/flowscope_runner.py` | Non-flat threshold sweep `[0.1..0.9]` & meaningful `Recall@5` |
| **P2.3** | Multi-language `synth_all.jsonl` eval splits & rules routing | `test-framework/eval/runners/flowscope_runner.py`, `synth_ingest.py` | Python + JS/TS/Go eval reports generated cleanly |

---

## 4. Implementation Status

- **P0.1–P0.3: implemented** in `test-framework` PR https://github.com/bsommers/ai-security-test-framework/pull/1 (negative_crossfile grouping, companion materialization, line remapping via difflib alignment rather than CST offsets). FlowScope metrics have not been re-run yet.
- **P1, P2: not started.**
