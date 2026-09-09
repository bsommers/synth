# Implementation Tasks: Interactive HTML Benchmark Dashboard Generator

**Feature**: `specs/012-benchmark-dashboard/spec.md`  
**Status**: Complete  

## Task List

- [x] **T001**: Author `tests/unit/test_generate_dashboard.py` specifying CLI arguments, HTML generation, metrics consistency, and error handling.
- [x] **T002**: Implement core data aggregation in `tools/generate_dashboard.py` integrating `evaluate_scanner`, `recall_by_shape`, `score_codeflows`, and `technique_mapping`.
- [x] **T003**: Implement self-contained HTML/CSS/SVG/JS dashboard rendering with KPI cards, comparison table, depth bar charts, CWE heatmap, and MITRE ATT&CK table.
- [x] **T004**: Add support for `--report-json` and `--corpus-summary` across all 8 languages.
- [x] **T005**: Verify all unit tests pass, verify CLI smoke tests in CI workflow, and update documentation.
