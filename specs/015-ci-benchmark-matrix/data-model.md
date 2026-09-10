# Data Model: Automated CI Benchmark Matrix & Badges

## 1. Badge Entities & Schemas

### 1.1 Badge Types & Metric Models

| Category | Badge Name | Label | Message / Value Format | Color Condition / Fixed Color |
|---|---|---|---|---|
| **Corpus** | `corpus-languages` | `languages` | `9 core + 5 mirrors` | `#007ec6` (blue) |
| **Corpus** | `corpus-findings` | `gold findings` | `{total_findings}` (e.g., `373`) | `#007ec6` (blue) |
| **Corpus** | `corpus-sanitizers` | `sanitizers` | `{total_sanitizers}` (e.g., `24`) | `#007ec6` (blue) |
| **Scanner Metric** | `{scanner}-{lang}-precision` | `{scanner} precision` | `{precision_pct}%` | $\ge 80\% \to$ `#4c1`, $\ge 70\% \to$ `#97ca00`, $\ge 60\% \to$ `#dfb317`, $\ge 40\% \to$ `#fe7d37`, $< 40\% \to$ `#e05d44` |
| **Scanner Metric** | `{scanner}-{lang}-recall` | `{scanner} recall` | `{recall_pct}%` | Same threshold scale |
| **Scanner Metric** | `{scanner}-{lang}-f1` | `{scanner} f1` | `{f1_pct}%` | Same threshold scale |
| **Scanner Metric** | `{scanner}-{lang}-resilience` | `{scanner} resilience` | `{resilience_pct}%` | Same threshold scale |

### 1.2 Shields.io JSON Endpoint Schema (v1)

```json
{
  "$schema": "https://shields.io/endpoint-schema.json",
  "schemaVersion": 1,
  "label": "string",
  "message": "string",
  "color": "string",
  "namedLogo": "optional string",
  "logoSvg": "optional string",
  "isError": false
}
```

### 1.3 Standalone SVG Badge Template

Pure SVG vector output using `<svg>` root, `<linearGradient>` or flat fill, `<rect rx="3">` containers, `<text>` rendered with system fonts (`DejaVu Sans,Verdana,Geneva,sans-serif`), text measurement based on character width approximations, and XML-escaped labels/messages.

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="{total_width}" height="20" role="img" aria-label="{label}: {message}">
  <title>{label}: {message}</title>
  <g shape-rendering="crispEdges">
    <rect width="{label_width}" height="20" fill="#555"/>
    <rect x="{label_width}" width="{message_width}" height="20" fill="{color}"/>
  </g>
  <g fill="#fff" text-anchor="middle" font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size="11">
    <text x="{label_center_x}" y="14">{escaped_label}</text>
    <text x="{message_center_x}" y="14">{escaped_message}</text>
  </g>
</svg>
```

---

## 2. Static Site Directory Layout (`site/`)

The output of `scripts/build_site.sh` constructs the following artifact hierarchy for static hosting / GitHub Pages:

```
site/
├── index.html                       # Global multi-language corpus & scanner benchmark dashboard
├── dashboard_python.html             # Dedicated language comparison dashboard (Python)
├── dashboard_javascript.html         # Dedicated language comparison dashboard (JavaScript)
├── dashboard_java.html               # Dedicated language comparison dashboard (Java)
├── dashboard_go.html                 # Dedicated language comparison dashboard (Go)
├── dashboard_csharp.html             # Dedicated language comparison dashboard (C#)
├── dashboard_c.html                  # Dedicated language comparison dashboard (C)
├── dashboard_cpp.html                # Dedicated language comparison dashboard (C++)
├── dashboard_rust.html               # Dedicated language comparison dashboard (Rust)
├── dashboard_zig.html                # Dedicated language comparison dashboard (Zig)
├── dashboard_sanitizers.html         # Dedicated defensive sanitizers evaluation dashboard
└── badges/
    ├── corpus-languages.svg
    ├── corpus-languages.json
    ├── corpus-findings.svg
    ├── corpus-findings.json
    ├── corpus-sanitizers.svg
    ├── corpus-sanitizers.json
    ├── semgrep-python-precision.svg
    ├── semgrep-python-precision.json
    ├── semgrep-python-recall.svg
    ├── semgrep-python-recall.json
    ├── semgrep-python-f1.svg
    ├── semgrep-python-f1.json
    ├── ... (all scanner / language permutations)
    └── badges.md                     # Markdown copy-paste snippets collection
```

---

## 3. GitHub Actions Workflow Entities

### 3.1 Fast CI Workflow (`.github/workflows/ci.yml`)
- **Triggers**: `push` on `master`, `pull_request` on `master`.
- **Matrix**: Python `3.11`, `3.12`, `3.13`, `3.14`.
- **Jobs**:
  - `test-and-verify`:
    - Run `pytest tests/ -v`.
    - Verify deterministic gold generation across **all 9 core languages** + **all 5 framework mirrors** (`git diff --exit-code corpus/`).
    - Validate MITRE technique mapping (`python tools/validate_technique_mapping.py`).
    - Smoke test CLI tools (`tools/evaluate_scanner.py --help`, `tools/generate_gold.py --help`, `tools/generate_dashboard.py --help`, `tools/generate_badges.py --help`, `scripts/build_site.sh --help`).

### 3.2 Benchmark & Deployment Workflow (`.github/workflows/benchmark.yml`)
- **Triggers**:
  - `workflow_dispatch`: Manual trigger with optional input parameters (e.g. `scanners` selector).
  - `schedule`: Commented out / disabled by default (`# - cron: '0 0 * * 0'`).
- **Permissions**: `contents: read`, `pages: write`, `id-token: write`.
- **Environment**: `github-pages`.
- **Jobs**:
  - `benchmark`: Runs scanners via `scripts/run_scanners.sh`, executes evaluation, packages site via `scripts/build_site.sh`.
  - `deploy`: Deploys `site/` artifact to GitHub Pages via official `actions/upload-pages-artifact@v3` and `actions/deploy-pages@v4`.
