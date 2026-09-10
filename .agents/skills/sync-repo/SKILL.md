---
name: sync-repo
description: "Sync the repository: pull authoritative updates from upstream (bsommers/synth) and push to organization origin (nonontic/synth)."
---

# Sync Repository (Upstream & Origin)

Use this skill when you or the user need to sync updates between the authoritative repository and the personal/organization repository.

## Remote Invariants
- **Upstream (Authoritative)**: `https://github.com/bsommers/synth.git` (`upstream`)
- **Organization Origin**: `https://github.com/nonontic/synth.git` (`origin`)
- **Main Branch**: `master`

## Quick Execution
Run the turnkey sync script:

```bash
./sync.sh
```

Or for status check without modifying anything:

```bash
./sync.sh --status
```

Or dry run:

```bash
./sync.sh --dry-run
```

## Manual Fallback Commands

```bash
# 1. Fetch & pull from authoritative upstream
git pull upstream master

# 2. Push to organization origin
git push origin master
```
