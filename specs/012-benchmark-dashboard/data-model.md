# Data Model: Dashboard Generator

## 1. Dashboard Input Model

```json
{
  "title": "Synth SAST Benchmark Dashboard",
  "generated_at": "2026-09-09T06:00:00Z",
  "summary": {
    "total_scanners": 2,
    "gold_findings": 50,
    "tolerance": 3
  },
  "scanners": [
    {
      "name": "Flowscope",
      "sarif_path": "results/flowscope.sarif",
      "metrics": {
        "True_Positives": 48,
        "False_Positives": 2,
        "False_Negatives": 2,
        "Precision": 0.96,
        "Recall": 0.96,
        "F1_Score": 0.96
      },
      "shapes": {
        "overall": { "gold": 50, "matched": 48, "recall": 0.96 },
        "single_function": { "gold": 37, "matched": 37, "recall": 1.0 },
        "interprocedural": { "gold": 9, "matched": 8, "recall": 0.8889 },
        "cross_file": { "gold": 4, "matched": 3, "recall": 0.75 }
      },
      "codeflows": {
        "flow_matched": 11,
        "flow_wrong_source": 0,
        "no_flow_reported": 2,
        "flow_fidelity": 0.8462
      },
      "cwe_breakdown": {
        "CWE-079": { "gold": 4, "matched": 4, "status": "detected" }
      }
    }
  ],
  "techniques": [
    {
      "cwe": "CWE-079",
      "name": "Cross-Site Scripting",
      "att_ck": ["T1059.007"],
      "atlas": ["AML.T0010"]
    }
  ]
}
```

## 2. Dashboard View Model

The HTML page renders 5 modular components:
1. **Header & KPI Summary Cards**: High-level comparison cards (Best F1, Top Precision, Top Recall, Total Findings).
2. **Scanner Comparison Matrix**: Interactive sortable table comparing all tools on precision, recall, F1, TP, FP, FN.
3. **Depth Degradation Visualizer**: Side-by-side grouped bar charts rendering recall retention across Single-Function vs Interprocedural vs Cross-File.
4. **CWE Heatmap & Matrix**: Grid view showing detection rates per CWE Top 25 class across all evaluated scanners.
5. **MITRE ATT&CK & ATLAS Threat Cross-Reference**: Collapsible table linking evaluated CWE weaknesses to enterprise cyber and AI threat vectors.
