# Task 15 Report: Statistical Uncertainty Integration in Dashboards and Badges (#74, #75, #76, #77)

## Status
**DONE**

- **Commit SHA**: `5f74bdb717cbe7682dd75a9a4661858546b432a2`
- **Branch**: `audit-remediation`

## Summary of Changes
1. **Confidence Intervals in Dashboard (`tools/generate_dashboard.py`)**:
   - Integrated `tools.stats.with_uncertainty` into scanner data model collection (`collect_scanner_data`), computing 95% confidence intervals for Precision, Recall, and F1.
   - Rendered 95% CI strings in the Scanner Performance Matrix HTML report table cells.
2. **Confidence Bounds in Badges (`tools/generate_badges.py`)**:
   - Extended `Badge` dataclass with `ci_95` and `uncertainty` fields.
   - Updated `generate_shields_json` to include `ci_95` / `ci_low` / `ci_high` and `uncertainty` metadata in Shields.io endpoint payloads.
   - Added `--include-ci` option and CI badge generation support in `generate_scanner_badges`.
3. **Firth Penalization and Regularized JMLE (`tools/stats.py`, `tools/irt_calibration.py`)**:
   - Added `firth_penalized_mle` helper in `tools/stats.py`.
   - Updated `rasch_jmle_calibration` in `tools/irt_calibration.py` with L2 ridge regularization and parameter clipping ($\beta, \theta \in [-4.0, 4.0]$) to guarantee numerical stability and convergence on extreme response patterns (0% / 100% item pass rates).
4. **Unit Tests**:
   - Added unit tests in `tests/unit/test_generate_dashboard.py`, `tests/unit/test_generate_badges.py`, `tests/unit/test_stats.py`, and `tests/unit/test_irt_calibration.py`.

## Test Results
```
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0
rootdir: /home/bill/src/synth
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, typeguard-4.4.4
collected 530 items

530 passed in 5.28s
```
