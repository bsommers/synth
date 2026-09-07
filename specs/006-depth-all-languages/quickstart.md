# Quickstart: Validating Depth Samples Across All Six Languages

A runnable validation guide. Definitions live in [data-model.md](./data-model.md); per-language
layout rules live in
[contracts/corpus-layout-multilang-depth-addendum.md](./contracts/corpus-layout-multilang-depth-addendum.md).

## Prerequisites

- Python 3.11 on `PATH`. No other toolchain: this repository never compiles any corpus sample.
- All six language corpora complete, with Python's depth coverage already landed (`005`).

## 1. Per-language isolation (SC-006)

Run after each language's samples land, before starting the next.

```bash
for lang in java go python rust zig c; do
  python tools/generate_gold.py --language "$lang" > /dev/null
done
git diff --stat -- 'corpus/*/gold.sarif.json'
```

**Expected**: only the language just worked on appears. Each language's rollout is independent, so a
change anywhere else means a shared code path regressed. `tests/contract/test_gold_files_unchanged.py`
pins this; update exactly one hash per language, as that language completes.

## 2. Self-consistency, every language (SC-001)

```bash
for lang in java go python rust zig c; do
  echo -n "$lang: "
  python tools/evaluate_scanner.py --gold "corpus/$lang/gold.sarif.json" \
                                    --scanner "corpus/$lang/gold.sarif.json" \
    | python -c "import json,sys; m=json.load(sys.stdin)['metrics']; print(m['Precision'], m['Recall'], m['True_Positives'])"
done
```

**Expected**: `1.0 1.0 <n>` for all six.

## 3. Every cross-file group yields one finding, at the sink

```bash
python - <<'EOF'
import json, pathlib
for lang in ["java", "go", "python", "rust", "zig", "c"]:
    gold = json.load(open(f"corpus/{lang}/gold.sarif.json"))
    uris = [r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
            for r in gold["runs"][0]["results"]]
    for group in sorted(pathlib.Path(f"corpus/{lang}").glob("cwe-*/vuln_crossfile_*")):
        hits = [u for u in uris if u.startswith(str(group) + "/")]
        assert len(hits) == 1, f"{group}: expected 1 finding, got {hits}"
        assert "handler" not in hits[0].lower(), f"{group}: finding is on the source, not the sink"
    print(f"{lang}: all cross-file groups OK")
EOF
```

## 4. The two layout constraints that are load-bearing (FR-006)

```bash
# C: a header must carry a prototype only — a body collapses the group into one translation unit
grep -l '{' corpus/c/cwe-*/vuln_crossfile_*/*.h 2>/dev/null && echo "FAIL: header contains a body" \
  || echo "C headers: prototypes only"

# Go: both files in a group must declare the SAME package, or gosec cannot read the group at all
python - <<'EOF'
import pathlib, re
for group in sorted(pathlib.Path("corpus/go").glob("cwe-*/*crossfile_*")):
    pkgs = {re.search(r"^package (\w+)", f.read_text(), re.M).group(1)
            for f in group.glob("*.go")}
    assert len(pkgs) == 1, f"{group}: files disagree on package {pkgs}"
print("Go groups: one package each")
EOF
```

## 5. The sink stays inert (SC-002, research.md §1/§5)

```bash
python -m pytest tests/contract/test_depth_sink_discipline.py -q
```

**Expected**: pass for every depth sample in every language. This is the check that would have caught
`005`'s defect, where a sink module composed its own dangerous value and made the "hardest" samples
the easiest. Arithmetic and indexing at the sink are deliberately allowed — they reveal nothing about
a value's origin, and forbidding them would exclude CWE-190 and CWE-787 entirely.

## 6. Recall by shape (SC-003)

```bash
python tools/recall_by_shape.py --gold corpus/go/gold.sarif.json \
                                 --scanner /path/to/gosec_output.sarif.json
```

Read the **per-class** breakdown, holding the class set fixed; aggregates are confounded by class
coverage. Real scanners already benchmarked here exist for Go (gosec) and Java/Go (Semgrep); Rust,
Zig, and C have none, so their numbers come from modelled fixtures and must be recorded as such.

Two predictions worth checking against reality:

- **CWE-078 stays detectable at any depth** wherever a scanner flags its sink by name. That is a
  property of the class, not a defect in the sample — the same was true for Python.
- **CWE-787 and CWE-125 should score zero** for any name-based scanner at any depth, because an
  indexed access has no name to match. A scanner that *does* find them is doing real analysis, and
  that is worth reporting.

## 7. Size guard rail (SC-007)

```bash
for lang in java go rust zig c; do
  echo "$lang: $(find corpus/$lang -type f ! -name 'gold.sarif.json' | wc -l) files"
done
```

**Expected**: Java 91, Go 91, Rust 110, Zig 109, C 112 — each roughly +45% on its pre-feature size,
inside the guard rail. Materially higher means the feature drifted toward volume and away from
discrimination per sample.
