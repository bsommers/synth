# Task 17 Report: Documentation and Threat Suite Status Synchronization (#81, #83, #84)

## Status
DONE

## Commit
`e488a2eb67fbcbecaf4ae5d8e6a9436afa4da19b`
`docs(audit): synchronize threat suite counts, confidence bounds, and sample sizes (#81, #83, #84)`

## Summary of Changes
1. **`corpus/STATUS.md`**:
   - Annotated async & event-loop suites with explicit sample counts and language indicators (`async-python`, `async-javascript`, `async-go`, `async-csharp`).
   - Annotated companion threat suites (`prompt-injection`, `adversarial`, `stored-injection`, `crypto-jwt-ssrf`, `iac-supply-chain`) with explicit sample counts ($N=9, N=8, N=14$), positive/negative breakdown, and single-language prototype indicators.
   - Annotated low-level assembly (`x86_64-asm`, `arm64-asm`, `wasm`) and polyglot microservice suites (`polyglot-microservices`).
   - Updated Solidity status entries to note the reclassification of smart contract arbitrary external calls from CWE-918 to CWE-829 (SWC-112).
2. **`docs/BENCHMARK_REPORT.md` & `docs/SCANNER_COMPARISON.md`**:
   - Documented 95% Clopper-Pearson exact confidence intervals for low-sample precision/recall evaluations ($n < 10$) alongside Wilson score intervals for $n \ge 10$.
   - Updated low-sample confidence interval figures across overall and per-shape evaluation tables.
   - Documented multi-language template clustering and effective sample size accounting ($N_{\text{eff}} \approx 449.3$ from $N_{\text{nominal}} \approx 700$, $\rho \approx 0.45$, $\text{DEFF} \approx 1.558$).
3. **`README.md` & `CLAUDE.md`**:
   - Updated test counts to 530 tests.
   - Documented CLI options including `--ci`, `--allow-aliases`, and exact confidence intervals.

## Test Verification Output
```
============================= 530 passed in 7.31s ==============================
```
