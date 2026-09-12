#!/usr/bin/env python3
"""Interactive HTML Benchmark Dashboard Generator.

Synthesizes evaluation metrics, depth recall breakdowns, codeflow fidelity,
and MITRE ATT&CK / ATLAS technique mappings into an interactive, self-contained HTML dashboard.

See specs/012-benchmark-dashboard/spec.md.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import sys
from typing import Any

# Ensure repository root is on sys.path for direct script execution
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.evaluate_scanner import evaluate_scanner, extract_findings_from_sarif  # noqa: E402
from tools.evaluate_sanitizers import evaluate_sanitizers  # noqa: E402
from tools.recall_by_shape import recall_by_shape, shape_of_uri  # noqa: E402
from tools.score_codeflows import score_codeflows  # noqa: E402
from tools.stats import with_uncertainty  # noqa: E402
from tools.technique_mapping import load_technique_mapping  # noqa: E402

ALL_LANGUAGES = ["java", "go", "python", "rust", "zig", "c", "cpp", "javascript", "csharp", "typescript", "php", "solidity"]
TECHNIQUE_MAPPING_PATH = REPO_ROOT / "corpus" / "TECHNIQUE_MAPPING.md"


def collect_scanner_data(
    gold_path: str,
    scanner_name: str,
    scanner_path: str,
    tolerance: int = 1,
) -> dict[str, Any]:
    """Evaluates a scanner against gold SARIF and collects all metric dimensions."""
    eval_res = evaluate_scanner(gold_path, scanner_path, tolerance=tolerance)
    metrics = eval_res["metrics"]

    shape_res = recall_by_shape(gold_path, scanner_path, tolerance=tolerance)
    codeflows_res = score_codeflows(gold_path, scanner_path, tolerance=tolerance)

    # Per-CWE breakdown
    gold_findings = extract_findings_from_sarif(gold_path)
    scanner_findings = extract_findings_from_sarif(scanner_path)

    for scan_find in scanner_findings:
        for gold_find in gold_findings:
            if gold_find.matched:
                continue
            if (
                scan_find.rule_id == gold_find.rule_id
                and scan_find.uri == gold_find.uri
                and abs(scan_find.start_line - gold_find.start_line) <= tolerance
            ):
                gold_find.matched = True
                break

    all_rule_ids = sorted(set(gf.rule_id for gf in gold_findings))
    cwe_breakdown: dict[str, dict[str, Any]] = {}
    for rule_id in all_rule_ids:
        total_g = sum(1 for gf in gold_findings if gf.rule_id == rule_id)
        matched_g = sum(1 for gf in gold_findings if gf.rule_id == rule_id and gf.matched)
        rec = round(matched_g / total_g, 4) if total_g else 0.0
        cwe_breakdown[rule_id] = {
            "gold": total_g,
            "matched": matched_g,
            "recall": rec,
            "status": "detected" if matched_g == total_g else ("partial" if matched_g > 0 else "missed"),
        }

    ff_overall = codeflows_res.get("flow_fidelity", {}).get("overall", {})
    eligible = ff_overall.get("eligible", 0)
    flow_matched = ff_overall.get("flow_matched", 0)
    flow_wrong_src = ff_overall.get("flow_wrong_source", 0)
    no_flow = ff_overall.get("no_flow_reported", 0)
    flow_fidelity = round(flow_matched / eligible, 4) if eligible > 0 else None

    sanitizer_res = evaluate_sanitizers(scanner_path)
    uncertainty_res = with_uncertainty(metrics)

    return {
        "name": scanner_name,
        "sarif_path": scanner_path,
        "metrics": metrics,
        "uncertainty": uncertainty_res,
        "shapes": shape_res["by_shape"],
        "overall_shape": shape_res["overall"],
        "by_class_shape": shape_res.get("by_class", {}),
        "codeflows": {
            "depth_samples_total": eligible,
            "flow_matched": flow_matched,
            "flow_wrong_source": flow_wrong_src,
            "no_flow_reported": no_flow,
            "flow_fidelity": flow_fidelity,
        },
        "sanitizers": sanitizer_res,
        "cwe_breakdown": cwe_breakdown,
    }


def collect_corpus_summary_data(corpus_dir: Path | str | None = None) -> dict[str, Any]:
    """Aggregates metrics and statistics across all supported languages in the corpus."""
    languages_data = {}
    total_findings = 0
    shape_totals = {"single_function": 0, "interprocedural": 0, "cross_file": 0}

    corpus_path = Path(corpus_dir) if corpus_dir else (REPO_ROOT / "corpus")
    for lang in ALL_LANGUAGES:
        gold_path = corpus_path / lang / "gold.sarif.json"
        if not gold_path.exists():
            continue
        findings = extract_findings_from_sarif(str(gold_path))
        classes = sorted(set(f.rule_id for f in findings))
        shapes = {"single_function": 0, "interprocedural": 0, "cross_file": 0}
        for f in findings:
            sh = shape_of_uri(f.uri)
            shapes[sh] = shapes.get(sh, 0) + 1
            shape_totals[sh] = shape_totals.get(sh, 0) + 1

        total_findings += len(findings)
        languages_data[lang] = {
            "classes_count": len(classes),
            "classes": classes,
            "findings_count": len(findings),
            "shapes": shapes,
        }

    mapping_file = corpus_path / "TECHNIQUE_MAPPING.md"
    if not mapping_file.exists():
        mapping_file = TECHNIQUE_MAPPING_PATH
    tech_mapping = load_technique_mapping(str(mapping_file)) if mapping_file.exists() else {}

    return {
        "is_corpus_summary": True,
        "total_languages": len(languages_data),
        "total_findings": total_findings,
        "shape_totals": shape_totals,
        "languages": languages_data,
        "technique_mapping": tech_mapping,
    }


def render_html_dashboard(data: dict[str, Any], title: str = "Synth SAST Benchmark Dashboard") -> str:
    """Generates a standalone, fully self-contained HTML5 dashboard with inline CSS, SVG, and JS."""
    generated_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    is_corpus_summary = data.get("is_corpus_summary", False)

    tech_mapping = data.get("technique_mapping")
    if tech_mapping is None:
        tech_mapping = load_technique_mapping(str(TECHNIQUE_MAPPING_PATH)) if TECHNIQUE_MAPPING_PATH.exists() else {}

    # Base HTML template with modern dark theme and responsive layout
    html_parts = []
    html_parts.append(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<style>
:root {{
  --bg-primary: #0f172a;
  --bg-secondary: #1e293b;
  --bg-card: #1e293b;
  --border-color: #334155;
  --text-primary: #f8fafc;
  --text-secondary: #94a3b8;
  --accent-primary: #38bdf8;
  --accent-secondary: #818cf8;
  --success: #34d399;
  --warning: #fbbf24;
  --danger: #f87171;
  --bar-bg: #334155;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background-color: var(--bg-primary);
  color: var(--text-primary);
  line-height: 1.5;
  padding: 24px;
}}
.container {{ max-width: 1300px; margin: 0 auto; }}
header {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 16px;
  margin-bottom: 24px;
}}
header h1 {{ font-size: 26px; font-weight: 700; color: var(--accent-primary); }}
header .meta {{ color: var(--text-secondary); font-size: 13px; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; margin-bottom: 24px; }}
.card {{
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 16px;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
}}
.card-title {{ font-size: 12px; font-weight: 600; text-transform: uppercase; color: var(--text-secondary); margin-bottom: 6px; }}
.card-value {{ font-size: 28px; font-weight: 700; color: var(--text-primary); }}
.card-subtitle {{ font-size: 12px; color: var(--accent-primary); margin-top: 4px; }}
section {{ margin-bottom: 32px; }}
section h2 {{ font-size: 18px; font-weight: 600; margin-bottom: 14px; color: var(--accent-secondary); display: flex; align-items: center; gap: 8px; }}
table {{
  width: 100%;
  border-collapse: collapse;
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  overflow: hidden;
}}
th, td {{
  padding: 12px 14px;
  text-align: left;
  border-bottom: 1px solid var(--border-color);
  font-size: 14px;
}}
th {{ background: #0f172a; color: var(--text-secondary); font-weight: 600; text-transform: uppercase; font-size: 11px; }}
tr:last-child td {{ border-bottom: none; }}
tr:hover td {{ background: rgba(255, 255, 255, 0.02); }}
.badge {{
  display: inline-block;
  padding: 3px 8px;
  border-radius: 9999px;
  font-size: 12px;
  font-weight: 600;
}}
.badge-success {{ background: rgba(52, 211, 153, 0.15); color: var(--success); }}
.badge-warning {{ background: rgba(251, 191, 36, 0.15); color: var(--warning); }}
.badge-danger {{ background: rgba(248, 113, 113, 0.15); color: var(--danger); }}
.badge-neutral {{ background: rgba(148, 163, 184, 0.15); color: var(--text-secondary); }}
.progress-bar-container {{
  width: 100%;
  height: 8px;
  background: var(--bar-bg);
  border-radius: 4px;
  overflow: hidden;
  margin-top: 4px;
}}
.progress-bar-fill {{ height: 100%; border-radius: 4px; }}
.filter-box {{
  margin-bottom: 16px;
  display: flex;
  gap: 12px;
}}
.search-input {{
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  color: var(--text-primary);
  padding: 8px 12px;
  border-radius: 6px;
  font-size: 14px;
  width: 300px;
}}
.search-input:focus {{ outline: none; border-color: var(--accent-primary); }}
.depth-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 16px;
}}
.heatmap-cell {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 700;
}}
</style>
</head>
<body>
<div class="container">
<header>
  <div>
    <h1>{html.escape(title)}</h1>
    <div class="meta">Synth Benchmark Suite &bull; Generated: {generated_time}</div>
  </div>
</header>
""")

    if is_corpus_summary:
        # Render Corpus Summary Mode
        total_lang = data["total_languages"]
        total_findings = data["total_findings"]
        sh_totals = data["shape_totals"]

        html_parts.append(f"""
<div class="grid">
  <div class="card">
    <div class="card-title">Supported Languages</div>
    <div class="card-value">{total_lang}</div>
    <div class="card-subtitle">Polyglot Corpus Ground Truth</div>
  </div>
  <div class="card">
    <div class="card-title">Total Gold Findings</div>
    <div class="card-value">{total_findings}</div>
    <div class="card-subtitle">Deterministic SARIF v2.1.0</div>
  </div>
  <div class="card">
    <div class="card-title">Single-Function Variants</div>
    <div class="card-value">{sh_totals.get('single_function', 0)}</div>
    <div class="card-subtitle">Base Intra-Procedural Rules</div>
  </div>
  <div class="card">
    <div class="card-title">Depth Flow Samples</div>
    <div class="card-value">{sh_totals.get('interprocedural', 0) + sh_totals.get('cross_file', 0)}</div>
    <div class="card-subtitle">Interprocedural & Cross-File Flows</div>
  </div>
</div>

<section>
  <h2>Corpus Overview by Language</h2>
  <table>
    <thead>
      <tr>
        <th>Language</th>
        <th>Applicable CWEs</th>
        <th>Total Findings</th>
        <th>Single-Function</th>
        <th>Interprocedural</th>
        <th>Cross-File</th>
        <th>Status</th>
      </tr>
    </thead>
    <tbody>
""")
        LANG_DISPLAY_NAMES = {
            "cpp": "C++",
            "csharp": "C#",
            "javascript": "JavaScript",
            "typescript": "TypeScript",
            "php": "PHP",
            "solidity": "Solidity",
            "c": "C",
            "go": "Go",
            "java": "Java",
            "python": "Python",
            "rust": "Rust",
            "zig": "Zig",
            "python-flask": "Python (Flask)",
            "javascript-express": "JavaScript (Express)",
            "java-spring": "Java (Spring)",
            "go-gin": "Go (Gin)",
            "csharp-aspnet": "C# (ASP.NET)",
            "async-python": "Python (Async)",
            "async-javascript": "JavaScript (Async)",
            "async-go": "Go (Async)",
            "async-csharp": "C# (Async)",
        }
        for lang, ldata in data["languages"].items():
            sh = ldata["shapes"]
            disp_name = LANG_DISPLAY_NAMES.get(lang.lower(), lang.capitalize())
            html_parts.append(f"""
      <tr data-language="{html.escape(lang.lower())}">
        <td><strong>{html.escape(disp_name)}</strong></td>
        <td>{ldata['classes_count']}</td>
        <td><strong>{ldata['findings_count']}</strong></td>
        <td>{sh.get('single_function', 0)}</td>
        <td>{sh.get('interprocedural', 0)}</td>
        <td>{sh.get('cross_file', 0)}</td>
        <td><span class="badge badge-success">Active Ground Truth</span></td>
      </tr>
""")
        html_parts.append("""
    </tbody>
  </table>
</section>
""")
    else:
        # Render Scanner Comparison Mode
        scanners = data.get("scanners", [])
        gold_findings_count = data.get("gold_findings", 0)

        # High-level KPIs
        best_f1_scanner = max(scanners, key=lambda s: s["metrics"]["F1_Score"]) if scanners else None

        html_parts.append(f"""
<div class="grid">
  <div class="card">
    <div class="card-title">Evaluated Scanners</div>
    <div class="card-value">{len(scanners)}</div>
    <div class="card-subtitle">Gold Standard Ground Truth: {gold_findings_count} findings</div>
  </div>
  <div class="card">
    <div class="card-title">Top Benchmark Performer</div>
    <div class="card-value">{html.escape(best_f1_scanner['name']) if best_f1_scanner else 'N/A'}</div>
    <div class="card-subtitle">F1: {best_f1_scanner['metrics']['F1_Score'] if best_f1_scanner else 0.0:.4f}</div>
  </div>
  <div class="card">
    <div class="card-title">Tolerance Window</div>
    <div class="card-value">&plusmn;{data.get('tolerance', 3)} lines</div>
    <div class="card-subtitle">Constitution Principle II</div>
  </div>
</div>

<section>
  <h2>Scanner Performance Matrix</h2>
  <table>
    <thead>
      <tr>
        <th>Scanner</th>
        <th>Precision</th>
        <th>Recall</th>
        <th>F1-Score</th>
        <th>True Positives</th>
        <th>False Positives</th>
        <th>False Negatives</th>
      </tr>
    </thead>
    <tbody>
""")
        for s in scanners:
            m = s["metrics"]
            u = s.get("uncertainty") or with_uncertainty(m)
            p_pct = round(m["Precision"] * 100, 1)
            r_pct = round(m["Recall"] * 100, 1)
            f1_pct = round(m["F1_Score"] * 100, 1)

            p_u = u.get("Precision", {})
            r_u = u.get("Recall", {})
            f1_u = u.get("F1_Score", {})

            p_lo = p_u.get("ci_low")
            p_hi = p_u.get("ci_high")
            r_lo = r_u.get("ci_low")
            r_hi = r_u.get("ci_high")
            f1_lo = f1_u.get("ci_low")
            f1_hi = f1_u.get("ci_high")

            p_ci_str = f"[{round(p_lo * 100, 1):.1f}%, {round(p_hi * 100, 1):.1f}%]" if p_lo is not None and p_hi is not None else ""
            r_ci_str = f"[{round(r_lo * 100, 1):.1f}%, {round(r_hi * 100, 1):.1f}%]" if r_lo is not None and r_hi is not None else ""
            f1_ci_str = f"[{round(f1_lo * 100, 1):.1f}%, {round(f1_hi * 100, 1):.1f}%]" if f1_lo is not None and f1_hi is not None else ""

            html_parts.append(f"""
      <tr>
        <td><strong>{html.escape(s['name'])}</strong></td>
        <td>
          <div><strong>{m['Precision']:.4f}</strong> ({p_pct}%)</div>
          <div style="font-size: 11px; color: var(--text-secondary); margin-top: 2px;">95% CI: {p_ci_str}</div>
          <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {p_pct}%; background: var(--accent-primary);"></div></div>
        </td>
        <td>
          <div><strong>{m['Recall']:.4f}</strong> ({r_pct}%)</div>
          <div style="font-size: 11px; color: var(--text-secondary); margin-top: 2px;">95% CI: {r_ci_str}</div>
          <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {r_pct}%; background: var(--accent-secondary);"></div></div>
        </td>
        <td>
          <div><strong>{m['F1_Score']:.4f}</strong> ({f1_pct}%)</div>
          <div style="font-size: 11px; color: var(--text-secondary); margin-top: 2px;">95% CI: {f1_ci_str}</div>
          <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {f1_pct}%; background: var(--success);"></div></div>
        </td>
        <td><span class="badge badge-success">{m['True_Positives']}</span></td>
        <td><span class="badge badge-danger">{m['False_Positives']}</span></td>
        <td><span class="badge badge-warning">{m['False_Negatives']}</span></td>
      </tr>
""")
        html_parts.append("""
    </tbody>
  </table>
</section>

<section>
  <h2>Depth Degradation Analysis</h2>
  <div class="depth-grid">
""")
        for s in scanners:
            sh = s["shapes"]
            cf = s.get("codeflows", {})
            sf_rec = sh.get("single_function", {}).get("recall")
            ip_rec = sh.get("interprocedural", {}).get("recall")
            cf_rec = sh.get("cross_file", {}).get("recall")
            flow_fid = cf.get("flow_fidelity")

            sf_pct = round((sf_rec or 0.0) * 100, 1)
            ip_pct = round((ip_rec or 0.0) * 100, 1)
            cf_pct = round((cf_rec or 0.0) * 100, 1)
            fid_pct = round((flow_fid or 0.0) * 100, 1) if flow_fid is not None else None

            html_parts.append(f"""
    <div class="card">
      <div style="font-weight: 700; font-size: 16px; margin-bottom: 12px; color: var(--accent-primary);">{html.escape(s['name'])}</div>
      
      <div style="margin-bottom: 10px;">
        <div style="display: flex; justify-content: space-between; font-size: 13px;">
          <span>Single-Function Recall</span>
          <strong>{sf_rec if sf_rec is not None else 'N/A'} ({sf_pct}%)</strong>
        </div>
        <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {sf_pct}%; background: var(--accent-primary);"></div></div>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="display: flex; justify-content: space-between; font-size: 13px;">
          <span>Interprocedural Recall</span>
          <strong>{ip_rec if ip_rec is not None else 'N/A'} ({ip_pct}%)</strong>
        </div>
        <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {ip_pct}%; background: var(--accent-secondary);"></div></div>
      </div>

      <div style="margin-bottom: 10px;">
        <div style="display: flex; justify-content: space-between; font-size: 13px;">
          <span>Cross-File Recall</span>
          <strong>{cf_rec if cf_rec is not None else 'N/A'} ({cf_pct}%)</strong>
        </div>
        <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {cf_pct}%; background: var(--warning);"></div></div>
      </div>

      <div style="margin-top: 14px; padding-top: 10px; border-top: 1px solid var(--border-color);">
        <div style="display: flex; justify-content: space-between; font-size: 13px;">
          <span>Taint Flow Fidelity</span>
          <strong>{flow_fid if flow_fid is not None else 'N/A'} {f'({fid_pct}%)' if fid_pct is not None else ''}</strong>
        </div>
        <div class="progress-bar-container"><div class="progress-bar-fill" style="width: {fid_pct or 0}%; background: var(--success);"></div></div>
      </div>
    </div>
""")
        html_parts.append("""
  </div>
</section>

<section>
  <h2>CWE Detection Matrix & Heatmap</h2>
  <div class="filter-box">
    <input type="text" id="cweSearch" class="search-input" placeholder="Search CWE classes..." onkeyup="filterCweTable()">
  </div>
  <table id="cweTable">
    <thead>
      <tr>
        <th>CWE ID</th>
        <th>Weakness Name</th>
        <th>Gold Findings</th>
""")
        for s in scanners:
            html_parts.append(f"        <th>{html.escape(s['name'])}</th>\n")
        html_parts.append("""
      </tr>
    </thead>
    <tbody>
""")
        # Collect all CWEs across scanners
        all_cwes = sorted(set(
            cwe for s in scanners for cwe in s.get("cwe_breakdown", {})
        ))
        for cwe in all_cwes:
            mapping_row = tech_mapping.get(cwe, {})
            name = mapping_row.get("name", cwe)
            gold_count = next(
                (s["cwe_breakdown"][cwe]["gold"] for s in scanners if cwe in s.get("cwe_breakdown", {})),
                0
            )

            html_parts.append(f"""
      <tr class="cwe-row">
        <td><strong>{html.escape(cwe)}</strong></td>
        <td>{html.escape(name)}</td>
        <td>{gold_count}</td>
""")
            for s in scanners:
                brk = s.get("cwe_breakdown", {}).get(cwe)
                if brk:
                    st = brk["status"]
                    rec = brk["recall"]
                    badge_cls = "badge-success" if st == "detected" else ("badge-warning" if st == "partial" else "badge-danger")
                    html_parts.append(f"""
        <td><span class="badge {badge_cls}">{brk['matched']}/{brk['gold']} ({int(rec * 100)}%)</span></td>
""")
                else:
                    html_parts.append("""
        <td><span class="badge badge-neutral">N/A</span></td>
""")
            html_parts.append("      </tr>\n")
        html_parts.append("""
    </tbody>
  </table>
</section>
""")

    # Section for MITRE ATT&CK and ATLAS Adversarial Technique Mapping
    html_parts.append("""
<section>
  <h2>MITRE ATT&CK & ATLAS Threat Matrix Mapping</h2>
  <table>
    <thead>
      <tr>
        <th>CWE ID</th>
        <th>Weakness Class</th>
        <th>ATT&CK Enterprise Techniques</th>
        <th>ATLAS AI Threat Techniques</th>
      </tr>
    </thead>
    <tbody>
""")
    for cwe_id, row in sorted(tech_mapping.items()):
        att_ids = row.get("attck", [])
        atlas_ids = row.get("atlas", [])
        note = row.get("note", cwe_id)
        att_str = ", ".join(att_ids) if att_ids else "None"
        atlas_str = ", ".join(atlas_ids) if atlas_ids else "None"
        html_parts.append(f"""
      <tr>
        <td><strong>{html.escape(cwe_id)}</strong></td>
        <td>{html.escape(note)}</td>
        <td><code>{html.escape(att_str)}</code></td>
        <td><code>{html.escape(atlas_str)}</code></td>
      </tr>
""")
    html_parts.append("""
    </tbody>
  </table>
</section>

<script>
function filterCweTable() {
  const input = document.getElementById('cweSearch');
  if (!input) return;
  const filter = input.value.toLowerCase();
  const rows = document.querySelectorAll('.cwe-row');
  rows.forEach(row => {
    const text = row.textContent.toLowerCase();
    row.style.display = text.includes(filter) ? '' : 'none';
  });
}
</script>
</div>
</body>
</html>
""")
    return "".join(html_parts)


def parse_scanner_arg(arg: str) -> tuple[str, str]:
    """Parses a ScannerName=path/to/sarif argument."""
    if "=" not in arg:
        p = Path(arg)
        return p.stem, arg
    name, path = arg.split("=", 1)
    return name.strip(), path.strip()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate interactive HTML benchmark dashboard from SARIF evaluations"
    )
    parser.add_argument(
        "--gold",
        help="Path to gold-standard SARIF ground truth file",
    )
    parser.add_argument(
        "--scanner",
        nargs="+",
        help="One or more scanner results specified as Name=path/to/sarif or path/to/sarif",
    )
    parser.add_argument(
        "--report-json",
        help="Path to pre-computed JSON evaluation report",
    )
    parser.add_argument(
        "--corpus-summary",
        action="store_true",
        help="Generate a dashboard summarizing all supported languages across the Synth corpus",
    )
    parser.add_argument(
        "--corpus-dir",
        help="Path to corpus directory (used with --corpus-summary or multi-language dashboard)",
    )
    parser.add_argument(
        "--output-dir",
        help="Directory where generated dashboard index.html will be saved",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="dashboard.html",
        help="Destination path for generated HTML dashboard (default: dashboard.html)",
    )
    parser.add_argument(
        "--title",
        default="Synth SAST Benchmark Dashboard",
        help="Dashboard title header",
    )
    parser.add_argument(
        "--tolerance",
        type=int,
        default=1,
        help="Proximity line tolerance for matching (default: 1)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output the aggregated dashboard data model to stdout as JSON",
    )

    args = parser.parse_args()

    if args.output_dir:
        out_dir = Path(args.output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        if args.output == "dashboard.html":
            args.output = str(out_dir / "index.html")
        else:
            args.output = str(out_dir / Path(args.output).name)

    if args.scanner:
        if not args.gold:
            print("Error: --gold is required when --scanner is provided", file=sys.stderr)
            return 1
        gold_path = Path(args.gold)
        if not gold_path.exists():
            print(f"Error: Gold file not found: {args.gold}", file=sys.stderr)
            return 1

        gold_findings = extract_findings_from_sarif(str(gold_path))
        scanners_data = []
        for s_arg in args.scanner:
            name, path_str = parse_scanner_arg(s_arg)
            s_path = Path(path_str)
            if not s_path.exists():
                print(f"Error: Scanner file not found: {path_str}", file=sys.stderr)
                return 1
            s_data = collect_scanner_data(str(gold_path), name, str(s_path), tolerance=args.tolerance)
            scanners_data.append(s_data)

        data = {
            "title": args.title,
            "gold_findings": len(gold_findings),
            "tolerance": args.tolerance,
            "scanners": scanners_data,
        }
    elif args.report_json:
        report_path = Path(args.report_json)
        if not report_path.exists():
            print(f"Error: Report file not found: {args.report_json}", file=sys.stderr)
            return 1
        data = json.loads(report_path.read_text(encoding="utf-8"))
    elif args.corpus_summary or args.corpus_dir or (not args.gold):
        corpus_dir = args.corpus_dir if args.corpus_dir else (REPO_ROOT / "corpus")
        data = collect_corpus_summary_data(corpus_dir=corpus_dir)
    else:
        print(
            "Error: Must specify either --scanner (with --gold), --report-json, or --corpus-summary",
            file=sys.stderr,
        )
        return 1

    if args.json:
        print(json.dumps(data, indent=2))
        return 0

    html_content = render_html_dashboard(data, title=args.title)
    out_path = Path(args.output)
    out_path.write_text(html_content, encoding="utf-8")
    print(f"Interactive benchmark dashboard generated: {out_path.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
