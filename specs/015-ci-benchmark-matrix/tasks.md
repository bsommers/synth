# Implementation Tasks: Automated CI Benchmark Matrix & Badges

**Feature**: `specs/015-ci-benchmark-matrix/spec.md`
**Status**: Complete

## Task List

- [x] **T001**: Create unit tests in `tests/unit/test_generate_badges.py` covering badge rendering, metric calculations, and CLI options.
- [x] **T002**: Implement `tools/generate_badges.py` with standard library only (`argparse`, `json`, `pathlib`, `sys`, `xml.sax.saxutils`) supporting SVG, Shields.io JSON, and Markdown generation.
- [x] **T003**: Create unit test in `tests/unit/test_build_site.py` for site packaging.
- [x] **T004**: Implement `scripts/build_site.sh` to package `site/` bundle with `index.html`, language dashboards, and `badges/`.
- [x] **T005**: Update `.github/workflows/ci.yml` with full 14-target (9 core + 5 mirrors) deterministic gold check and CLI smoke tests.
- [x] **T006**: Create `.github/workflows/benchmark.yml` with `workflow_dispatch`, disabled cron triggers, scanner execution, and GitHub Pages deployment.
- [x] **T007**: Run `scripts/build_site.sh` locally to verify full site packaging and badge generation.
- [x] **T008**: Update `README.md`, `CLAUDE.md`, and `docs/ROADMAP.md` reflecting Feature 015 completion.
- [x] **T009**: Execute full test suite (`pytest tests/ -v`) and verify clean state.

