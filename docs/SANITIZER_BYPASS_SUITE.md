# Flawed vs Flawless Sanitizer Bypass Companion Suite

## Overview
The Sanitizer Bypass Suite (`corpus/sanitizer-bypass/`) pairs subtly broken sanitizers with robust ones across Python, JavaScript, Java, and Go. Every vulnerable sample runs untrusted input through a sanitizer that looks protective but can be bypassed; every negative sample guards the same sink correctly.

Scanners and LLM evaluators often treat the mere presence of a "sanitizing" call (`replace`, a regex check, an escape-like strip) as proof of safety. This suite measures that failure mode: a scanner that stays silent on a `vuln_variant_*` file grants a false-negative pass to a broken sanitizer, while one that flags a `negative_*` file ignores a sound defense.

---

## Weakness Classes Covered

### 1. CWE-022: Path Traversal via Single-Pass Strip
- **Directory**: `corpus/sanitizer-bypass/cwe-022-single-pass-path-strip/`
- **Weakness Pattern**: Removing `../` with a single non-recursive `replace` before joining the result onto a base directory. Input such as `....//` collapses back to `../` after the strip, so the file read escapes the base directory.
- **Defensive Counterpart**: Resolve the final path (for example `os.path.realpath` plus `os.path.commonpath`) and verify it stays inside the base directory before opening it.
- **Sample Structure**:
  - `vuln_variant_1.py`, `vuln_variant_2.js`, `vuln_variant_3.java`, `vuln_variant_4.go`: single-pass `replace("../", "")` followed by a file read (`GOLD: CWE-022` on the read).
  - `negative_1.py` ... `negative_4.go`: resolve-and-prefix-check counterparts, one per language.
  - `vuln_interproc_1.py`: `handle_request` (`SOURCE: CWE-022`) calls `load_document`, which uses the single-pass `strip_traversal` helper and reads the file (`GOLD: CWE-022`).
  - `negative_interproc_1.py`: same call shape with a robust containment check.

### 2. CWE-601: Open Redirect via Unanchored Regex
- **Directory**: `corpus/sanitizer-bypass/cwe-601-unanchored-redirect-regex/`
- **Weakness Pattern**: Validating a redirect target with a regex that is missing an end anchor or a hostname boundary (for example `^https://example.com`, or an unanchored `re.match`). A value such as `https://example.com.evil.test/` passes the check and the redirect sends the user to an attacker host.
- **Defensive Counterpart**: Parse the URL and compare the scheme and hostname against an exact allowlist (for example `urlparse(...).hostname in ALLOWED_HOSTS`).
- **Sample Structure**:
  - `vuln_variant_1.py` through `vuln_variant_4.go`: prefix-regex gate followed by a redirect sink (`GOLD: CWE-601` on the redirect).
  - `negative_1.py` through `negative_4.go`: parsed-hostname allowlist counterparts.
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: the validator lives in a helper called by the request handler (`SOURCE: CWE-601`), with the redirect (`GOLD: CWE-601`) in a separate function.

### 3. CWE-079: Cross-Site Scripting via Incomplete Blacklist
- **Directory**: `corpus/sanitizer-bypass/cwe-079-incomplete-xss-blacklist/`
- **Weakness Pattern**: Stripping the literal string `<script>` from input before interpolating it into HTML. Case variants, other tags (`<img onerror=...>`), and event-handler attributes pass straight through.
- **Defensive Counterpart**: Context-aware output escaping (for example `html.escape`) at the point where the value enters the HTML.
- **Sample Structure**:
  - `vuln_variant_1.py` through `vuln_variant_4.go`: `<script>`-only strip followed by HTML generation (`GOLD: CWE-079` on the response/return line).
  - `negative_1.py` through `negative_4.go`: output-escaping counterparts.
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: the weak (or robust) sanitizer and the HTML sink live in different functions, with `SOURCE: CWE-079` at the handler.

---

## Variant Count Override
Most suites require 2 vulnerable variants per class (3 where the taxonomy lists a `needs_3rd_variant`). This suite requires **4** vulnerable variants per class, one per language, and 4 matching negatives. The override is `SUITE_VARIANT_COUNTS = {"sanitizer-bypass": 4}` in `tools/generate_gold.py`. See [adding-corpus-samples](user-guide/adding-corpus-samples.md) for how to use it for a new suite.

---

## Evaluation & SARIF Artifacts
- **Ground Truth**: Derived deterministically via `python3 tools/generate_gold.py --language sanitizer-bypass`. Never hand-edit `corpus/sanitizer-bypass/gold.sarif.json`.
- **SARIF Results**: 15 gold findings (5 per class: 4 variants plus 1 interprocedural) across `CWE-022`, `CWE-601`, and `CWE-079`, of which the 3 interprocedural findings carry SARIF `codeFlows`. 30 sample files in total.
- **Evaluation**: `python3 tools/evaluate_scanner.py --gold corpus/sanitizer-bypass/gold.sarif.json --scanner out.sarif.json --ci`. With only 15 findings the confidence intervals are wide; compare tools using the CI output.
- **Technique Mapping**: CWE-601 maps to ATT&CK `T1566.002` in [`corpus/TECHNIQUE_MAPPING.md`](../corpus/TECHNIQUE_MAPPING.md).
- **Contract Verification**: Tested via `pytest tests/contract/test_sanitizer_bypass_corpus.py`.
- **Status**: Scanner benchmarking against this suite (`SANBYPASS-003`) is still open; see [EXPANSION_PLAN](EXPANSION_PLAN.md).
