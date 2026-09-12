### Task 15: Statistical Uncertainty Integration in Dashboards and Badges (#74, #75, #76, #77)

**Files:**
- Modify: `tools/generate_dashboard.py`
- Modify: `tools/generate_badges.py`
- Modify: `tools/stats.py`
- Modify: `tools/irt_calibration.py`
- Test: `tests/unit/test_generate_dashboard.py`, `tests/unit/test_generate_badges.py`, `tests/unit/test_stats.py`, `tests/unit/test_irt_calibration.py`

**Background & Requirements:**
1. **Confidence Intervals in Dashboard**:
   - `tools/generate_dashboard.py`: When rendering tool performance tables, include 95% Clopper-Pearson / Wilson confidence intervals (from `tools.stats.with_uncertainty` or `tools.stats.clopper_pearson_interval` / `wilson_interval`) for Precision, Recall, and F1 estimates (e.g. `92.5% [85.1%, 96.9%]`) or dedicated CI columns / tooltip formatting in HTML reports.
2. **Confidence Intervals in Badges**:
   - `tools/generate_badges.py`: Support rendering uncertainty / confidence bounds in badge generation or metadata output.
3. **Firth Regularization / Penalized JMLE in IRT Calibration**:
   - `tools/irt_calibration.py`: Extreme response patterns (0% or 100% item pass rates) lead to item parameter divergence in Joint Maximum Likelihood Estimation (JMLE). Add a Firth penalization / L2 ridge regularization or parameter clipping (e.g. bounding difficulty parameters $\beta \in [-4.0, 4.0]$ and adding a quadratic penalty / Firth prior) to guarantee convergence.
4. **Unit Tests**:
   - Update / add tests in `tests/unit/test_generate_dashboard.py`, `tests/unit/test_generate_badges.py`, `tests/unit/test_stats.py`, and `tests/unit/test_irt_calibration.py`.
5. **Constraints**:
   - Python standard library only for all files in `tools/`.
   - Run `pytest` to ensure all unit and contract tests pass.
6. **Commit**: `feat(stats): integrate 95% confidence intervals into dashboard/badges and regularize IRT JMLE (#74, #75, #76, #77)`

**Output Required:**
Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, and test summary.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-15-report.md`
