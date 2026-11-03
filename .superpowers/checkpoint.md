# Checkpoint — Phase 3.2: Sanitizer Bypass Matrix — 2026-10-28

**Status:** SANBYPASS-001/002 COMPLETE locally (committed, NOT pushed); SANBYPASS-003 open.

## Done (with evidence)
- Released v2.3.0 (docs + Phase 2) — pushed to upstream and origin, tag `v2.3.0`.
- `corpus/sanitizer-bypass/`: 3 classes (CWE-022/601/079) x 4 languages (py/js/java/go), bypassable vs robust pairs + 3 Python interproc pairs.
  - `python3 tools/generate_gold.py --language sanitizer-bypass` → `classes_found: 3, findings_written: 15` (3 with codeFlows)
- `tools/generate_gold.py`: `SUITE_VARIANT_COUNTS = {"sanitizer-bypass": 4}` (deliberate per-suite override of the 2/3 variant rule).
- Taxonomy + CWE-601→T1566.002 mapping; `validate_technique_mapping.py` → `classes_checked: 36, unmapped: []`.
- `pytest -q` → `566 passed`.
- Docs synced (incl. new `docs/SANITIZER_BYPASS_SUITE.md`, CHANGELOG 2.4.0 Unreleased).

## Failed / blocked
- None.

## Bugs fixed (don't reintroduce)
- Java CWE-601 sample used `example\\.com`; the RFC-2606 safety scan only normalizes `\.`, so the literal is `example.com` (still unanchored).

## State that may have changed
- Phase 3.2 commit is local only; upstream may have new commits. `git fetch upstream` before pushing.

## Next steps
1. Verify: `pytest -q` (expect 566), `python3 tools/validate_technique_mapping.py` (36, 0 unmapped), `git status -s`.
2. SANBYPASS-003: run real scanners against corpus/sanitizer-bypass and report which pass the bypassable sanitizers (needs scanner SARIF).
3. Push when ready: `git pull --rebase upstream master && ./sync.sh`; release 2.4.0 then.

## Update 2026-10-30
- Phase 3.2 + landing page (`pages/`) pushed to upstream and origin at f8f6dee. v2.3.0 tag pushed; 2.4.0 NOT released.
- Pages deploy ON HOLD by user: bsommers/synth is private (free plan can't enable Pages; its benchmark workflow is disabled). User will make synth public ~2026-10-31, then: enable Pages (build_type=workflow) and dispatch benchmark.yml.
- LAVA comparison done from a scratch clone (read-only); not part of the repo.
