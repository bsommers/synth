# Checkpoint — Phase 2: Tier 2 Modern Weaknesses Expansion — 2026-10-28

**Status:** COMPLETE (Phase 2 finished; ready for Phase 3.2 or Issue #30/#32)

## Done (with evidence)
- **Subphase 2.1 & 2.2 (`corpus/crypto-jwt-ssrf/`)**: Expanded to 6 CWE classes (`CWE-327`, `CWE-328`, `CWE-338`, `CWE-347`, `CWE-798`, `CWE-918`), 36 sample files, 19 gold findings (7 with SARIF `codeFlows`) across Python, Go, JS, Java, and C#.
  - `python3 tools/generate_gold.py --language crypto-jwt-ssrf` → `classes_found: 6, findings_written: 19`
- **Subphase 2.3 (`corpus/concurrency-toctou/`)**: Created new companion suite with 3 classes (`cwe-367-toctou-filesystem`, `cwe-362-shared-state-race`, `cwe-362-async-task-race`), 22 sample files, 10 gold findings (4 with SARIF `codeFlows`) across Python, C, C++, Go, and Java.
  - `python3 tools/generate_gold.py --language concurrency-toctou` → `classes_found: 3, findings_written: 10`
- **Subphase 2.4 (`corpus/xxe-deserialization/`)**: Created new companion suite with 3 classes (`cwe-611-xxe-injection`, `cwe-776-xml-entity-expansion`, `cwe-502-unsafe-deserialization`), 26 sample files, 11 gold findings (5 with SARIF `codeFlows`) across Python, Java, C#, and PHP.
  - `python3 tools/generate_gold.py --language xxe-deserialization` → `classes_found: 3, findings_written: 11`
- **Taxonomy, Technique Mappings & Contract Tests**:
  - Updated `corpus/TAXONOMY.md`, `corpus/TECHNIQUE_MAPPING.md`, `tools/technique_mapping.py`, `tools/generate_gold.py`, `tests/contract/test_depth_sink_discipline.py`, and `tests/contract/test_gold_files_unchanged.py`.
  - `python3 tools/validate_technique_mapping.py` → `classes_checked: 35, unmapped: [], malformed_ids: []`
  - `pytest -q` → `557 passed in 5.44s`
- **Documentation Coherence**:
  - Synchronized `README.md`, `CLAUDE.md`, `corpus/STATUS.md`, `corpus/README.md`, `docs/ROADMAP.md`, `docs/CORPUS.md`, `docs/ARCHITECTURE.md`, `docs/DEVELOPMENT.md`, `docs/QUICKSTART_CHEATSHEET.md`, `docs/EXPANSION_PLAN.md`, `docs/CHANGELOG.md`, `docs/CRYPTO_JWT_SSRF_SUITE.md`, `docs/CONCURRENCY_TOCTOU_SUITE.md`, and `docs/XXE_DESERIALIZATION_SUITE.md` (0 broken markdown links).

## Failed / blocked (with root cause)
- None.

## Bugs fixed this session (so they aren't reintroduced)
- `corpus/TAXONOMY.md`: Line 159 in the 11-language CWE Top 25 table had been accidentally changed from `CWE-918 | ssrf` to `CWE-829` during commit `46ee0ae` (which was meant only for the Solidity table). Restored `CWE-918 | ssrf` in the main table while retaining `CWE-829` in the Solidity table and added the Tier 2 Modern Weaknesses taxonomy section after the Solidity section so `_load_needs_3rd_variant` remains unaffected.
- `tests/contract/test_evaluate_scanner_unchanged.py` pins the SHA-256 of `tools/evaluate_scanner.py`; CWE alias additions (`CWE-327`<->`CWE-328`, `CWE-362`<->`CWE-367`, `CWE-611`<->`CWE-776`) live in `tools/technique_mapping.py` (`RULE_ALIASES`), leaving `tools/evaluate_scanner.py` untouched.

## State that may have changed
- Phase 2 changes committed locally on `master` (not yet pushed to `upstream`/`origin` to conserve GitHub Actions CI minutes; run `./sync.sh` when ready to push).

## Next steps (exact commands, in order)
1. Verify baseline on resume:
   ```bash
   pytest -q
   python3 tools/validate_technique_mapping.py
   git status -s
   ```
   Expect `557 passed` and `35` classes checked with `0` unmapped.
2. Choose next roadmap workstream from `docs/EXPANSION_PLAN.md` / `.audit/issues/`:
   - **Option A — Phase 3.2 (Flawed vs. Flawless Sanitizer Bypass Matrix)**: Paired bypassable vs. robust sanitizer samples in `corpus/sanitizers/` or `corpus/sanitizer-bypass/`.
   - **Option B — Issue #30 (Phase 4.1 Polyglot Prompt-Injection & Adversarial Expansion)**: Port `corpus/prompt-injection/` and `corpus/adversarial/` to Go, Java, and TypeScript; add Unicode steganography (`\u200b`, `\u202e`) and tool-use hijacking vectors.
   - **Option C — Issue #32 (Phase 4.2 Realism Expansion)**: Add gRPC/Protobuf/message-queue flows to `corpus/polyglot-microservices/`, `pull_request_target` CI/CD workflows to `corpus/iac-supply-chain/`, and async workers to `corpus/stored-injection/`.
3. When ready to push to remotes:
   ```bash
   ./sync.sh
   ```
