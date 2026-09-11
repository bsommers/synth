# Antigravity Workspace Guidelines (Synth)

## Repository & Remote Configuration
- **Authoritative Upstream**: `https://github.com/bsommers/synth.git` (`upstream`)
- **Organization Origin**: `https://github.com/nonontic/synth.git` (`origin`)
- **Main Branch**: `master`

## Daily Sync Workflow
To synchronize the repository:
```bash
./sync.sh           # Pulls from upstream and pushes to origin
./sync.sh --status  # Checks remote synchronization state
./sync.sh --dry-run # Previews sync actions
```

## Architectural Contracts
1. **Zero External Dependencies for Tooling**: Tools in `tools/` must use Python standard library only. `pytest` is used solely for tests.
2. **Deterministic Gold Generation**: Never hand-edit `corpus/<lang>/gold.sarif.json`. Regenerate using `python tools/generate_gold.py --language <lang>`.
3. **Subagent Model Selection**: Default to lighter / faster models (`flash`, `flash_lite`) for mechanical, templated, repetitive, and file-reading subagent tasks.
4. **Documentation Coherence Invariant**: Whenever a new feature, corpus, language, or depth suite is added or modified, documentation (`README.md`, `docs/*`, `corpus/STATUS.md`, `CLAUDE.md`, `CHANGELOG.md`, `QUICKSTART_CHEATSHEET.md`) must be refreshed to reflect accurate counts, commands, test totals, and cross-references.

