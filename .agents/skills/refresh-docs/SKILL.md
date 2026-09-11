---
name: refresh-docs
description: "Audit, update, and synchronize all repository documentation, tables, test totals, and cross-references whenever a new feature, corpus, or suite is added."
---

# Refresh Documentation Skill (`refresh-docs`)

Use this skill whenever a new feature, corpus, language, or depth suite is completed or modified, ensuring that all repository documentation, status tables, changelogs, commands, and cross-references stay strictly coherent and up-to-date.

---

## The Documentation Coherence Contract

Every feature addition or corpus modification must verify and update the following core artifacts:

1. **Root Readmes & Guides**:
   - `README.md`: Update language counts, suite lists, test count, and documentation index.
   - `CLAUDE.md`: Update supported language list, suite counts, total test count, command list, and completed features.
   - `GEMINI.md` & `AGENTS.md`: Maintain remote sync workflow, guidelines, and active architectural invariants.
2. **Detailed Documentation (`docs/`)**:
   - `docs/ARCHITECTURE.md`: Reflect newly added corpus directories, tools, tests, and data flow.
   - `docs/CORPUS.md`: Update coverage tables, companion mirrors, async suites, and discipline axes.
   - `docs/DEVELOPMENT.md`: Update test commands, test suite counts, and testing guides.
   - `docs/QUICKSTART_CHEATSHEET.md`: Update dashboard commands, language matrix, and test totals.
   - `docs/ROADMAP.md`: Document completed features and milestones.
   - `docs/CHANGELOG.md`: Record new releases adhering to Keep a Changelog and Semantic Versioning.
3. **Corpus State Records (`corpus/`)**:
   - `corpus/STATUS.md`: Append date-stamped completion record for newly validated corpora/suites.
   - `corpus/README.md`: Update layout diagrams, suite listings, and false-positive discipline entries.
   - `corpus/TAXONOMY.md`: Ensure per-language CWE applicability and variant flags are updated.

---

## Verification & Audit Workflow

### Step 1: Run Full Test Suite
Ensure all contract, discipline, and unit tests pass:
```bash
python3 -m pytest tests/ -v
```

### Step 2: Audit Internal Markdown Links
Run the link integrity check to ensure zero broken relative links across all markdown documents:
```bash
python3 -c "
import os, re
from pathlib import Path

root = Path('.')
md_files = list(root.glob('*.md')) + list(root.glob('docs/**/*.md')) + list(root.glob('corpus/**/*.md'))

broken = []
for md in md_files:
    content = md.read_text(encoding='utf-8')
    links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
    for text, link in links:
        if link.startswith(('http://', 'https://', '#', 'mailto:', 'file:///home/')):
            continue
        link_path = link.split('#')[0]
        if not link_path:
            continue
        target = (md.parent / link_path).resolve()
        if not target.exists():
            broken.append((str(md), link, str(target)))

if broken:
    print(f'ERROR: Found {len(broken)} broken links:')
    for f, l, t in broken:
        print(f'  {f} -> {l} (resolved: {t})')
    exit(1)
else:
    print('All documentation links resolve successfully!')
"
```

### Step 3: Git Commit & Sync
Commit updated documentation and synchronize remotes:
```bash
git add .
git commit -m \"docs: refresh documentation, cross-references, and test counts\"
./sync.sh
```
