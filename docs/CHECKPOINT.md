# Checkpoint — 2026-10-30

**Status:** Phase 3.2 and the landing page are pushed. LAVA review is saved. Pages deploy is on hold.

## Done (with evidence)
- v2.3.0 released: docs, user guide, Phase 2 suites. Tag pushed to upstream and origin.
- Phase 3.2 `corpus/sanitizer-bypass/` (CWE-022/601/079 x py/js/java/go): 15 gold findings, `pytest -q` → 566 passed. Pushed at f8f6dee.
- Landing page `pages/index.html`, `logo.svg`, `favicon.svg`; `scripts/build_site.sh` publishes it as `site/index.html` and moves the dashboard to `site/dashboard.html`.
- LAVA comparison saved to `docs/LAVA_COMPARISON.md` (read-only review of a scratch clone; ⚠ rows are from background knowledge).

## Failed / blocked
- GitHub Pages: `bsommers/synth` is private on a plan without Pages (HTTP 422), and its `benchmark.yml` workflow is disabled. Enabling Pages on `nonontic/synth` was denied by the permission classifier and not retried.

## Authorizations
- User said to hold Pages. They plan to make synth public around 2026-10-31.

## State that may have changed
- `docs/LAVA_COMPARISON.md`, `docs/CHECKPOINT.md`, `.superpowers/checkpoint.md` are uncommitted local changes.
- 2.4.0 (CHANGELOG "Unreleased") is NOT released or tagged.

## Next steps
1. `git status -s`, `pytest -q` (expect 566 passed).
2. After synth is public: `gh api -X POST repos/bsommers/synth/pages -f build_type=workflow`, enable the `benchmark.yml` workflow, then `gh workflow run benchmark.yml -R bsommers/synth`.
3. Optional: release 2.4.0 (bump pyproject, tag v2.4.0, push).
4. Open roadmap: SANBYPASS-003 (scanner benchmarking), Issue #30, Issue #32.
