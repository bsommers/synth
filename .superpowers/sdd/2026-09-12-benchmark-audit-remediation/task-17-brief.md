### Task 17: Documentation and Threat Suite Status Synchronization (#81, #83, #84)

**Files:**
- Modify: `corpus/STATUS.md`
- Modify: `README.md`
- Modify: `CLAUDE.md`
- Modify: `docs/BENCHMARK_REPORT.md`
- Modify: `docs/SCANNER_COMPARISON.md`
- Test: All tests pass with `pytest`

**Requirements:**
1. In `corpus/STATUS.md`:
   - Annotate threat suites (prompt injection, adversarial, stored injection, crypto JWT SSRF, iac supply chain, async event loop) with explicit sample counts (N=9 per suite where applicable) and language indicators.
   - Update Solidity CWE-918 reference to CWE-829 (SWC-112 untrusted external call).
2. In `docs/BENCHMARK_REPORT.md` and `docs/SCANNER_COMPARISON.md`:
   - Document the use of 95% Clopper-Pearson / Wilson confidence intervals for low-sample precision/recall evaluations.
   - Note the multi-language template clustering and $N_{\text{eff}}$ effective sample size accounting.
3. In `README.md` and `CLAUDE.md`:
   - Ensure accurate test counts, tool options (e.g. `--ci`, `--allow-aliases`, `--metadata-dir`), and verified stats.
4. Run `pytest` to ensure all 530+ tests pass.
5. Commit: `docs(audit): synchronize threat suite counts, confidence bounds, and sample sizes (#81, #83, #84)`

**Output Required:**
Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, and test summary.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-17-report.md`
