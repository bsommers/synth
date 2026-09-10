#!/usr/bin/env bash
# Reproduce the measurements in docs/SCANNER_COMPARISON.md end to end.
#
#   ./scripts/setup_scanners.sh     # once
#   ./scripts/run_scanners.sh       # every time
#
# Writes raw + remapped SARIF to .scanners/out/, then prints overall metrics and per-shape recall
# for each scanner/language pair.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"
VENV="$REPO_ROOT/.scanners/venv"
BIN="$REPO_ROOT/.scanners/bin"
OUT="$REPO_ROOT/.scanners/out"

[[ -x "$VENV/bin/semgrep" ]] || { echo "Run ./scripts/setup_scanners.sh first."; exit 1; }
mkdir -p "$OUT"

remap () {  # scanner language raw [path-map]
    python3 scripts/remap_scanner_output.py --scanner "$1" --language "$2" \
        --input "$3" --output "$OUT/$1-$2.remapped.sarif.json" \
        ${4:+--path-map "$4"} > /dev/null
}

report () {  # scanner language
    local f="$OUT/$1-$2.remapped.sarif.json"
    [[ -f "$f" ]] || return 0
    echo "--- $1 on $2"
    python3 -c "
from tools.evaluate_scanner import evaluate_scanner
m = evaluate_scanner('corpus/$2/gold.sarif.json', '$f')['metrics']
print(f\"    TP={m['True_Positives']} FP={m['False_Positives']} FN={m['False_Negatives']} \"
      f\"P={m['Precision']} R={m['Recall']}\")"
    python3 tools/recall_by_shape.py --gold "corpus/$2/gold.sarif.json" --scanner "$f" \
      | python3 -c "
import json, sys
d = json.load(sys.stdin)
# Restrict to classes the scanner demonstrably has a rule for: the sharpest comparison, since it
# holds coverage fixed and varies only depth (docs/SCANNER_COMPARISON.md).
detectable = [c for c, r in d['by_class'].items()
              if r['single_function']['gold'] and r['single_function']['matched']]
if not detectable:
    print('    (no class detected at all)'); raise SystemExit
tot = {s: [0, 0] for s in ('single_function', 'interprocedural', 'cross_file')}
for c in detectable:
    for s in tot:
        v = d['by_class'][c][s]; tot[s][0] += v['matched']; tot[s][1] += v['gold']
print('    detectable classes:', ', '.join(sorted(detectable)))
for s, (m, g) in tot.items():
    print(f'      {s:18} {m}/{g} = ' + (f'{m/g:.3f}' if g else '-'))"
}

echo "==> semgrep (python, go, java)"
for lang in python go java; do
    "$VENV/bin/semgrep" scan --config=p/security-audit --sarif \
        --output="$OUT/semgrep-$lang.raw.json" --quiet "corpus/$lang" 2>/dev/null || true
    remap semgrep "$lang" "$OUT/semgrep-$lang.raw.json"
done

# csharp uses p/csharp rather than p/security-audit: the cached p/security-audit pack pulls in
# no C#-specific rules at all (verified empirically — 0 findings, only <multilang>/json rules
# matched), while p/csharp brings 27 real C# rules.
echo "==> semgrep (csharp, via p/csharp)"
"$VENV/bin/semgrep" scan --config=p/csharp --sarif \
    --output="$OUT/semgrep-csharp.raw.json" --quiet "corpus/csharp" 2>/dev/null || true
remap semgrep csharp "$OUT/semgrep-csharp.raw.json"

echo "==> bandit (python)"
"$VENV/bin/bandit" -r corpus/python -f json -o "$OUT/bandit-python.raw.json" -q 2>/dev/null || true
remap bandit python "$OUT/bandit-python.raw.json"

echo "==> flawfinder (c)"
"$VENV/bin/flawfinder" --sarif corpus/c > "$OUT/flawfinder-c.raw.json" 2>/dev/null || true
remap flawfinder c "$OUT/flawfinder-c.raw.json"

# gosec needs every .go file in a directory to share one package, which corpus/go/ deliberately
# violates (each sample file has its own package). Stage each sample into its own directory first,
# then map result paths back. Running gosec in place silently finds almost nothing.
if [[ -x "$BIN/gosec" ]]; then
    echo "==> gosec (go, via staged tree)"
    rm -rf "$OUT/gostage"
    python3 - <<'PY'
import json, pathlib, shutil
out = pathlib.Path(".scanners/out"); stage = out / "gostage"; mapping = {}
for cls in sorted(pathlib.Path("corpus/go").glob("cwe-*")):
    for f in sorted(cls.glob("*.go")):                       # single-file samples: one dir each
        dest = stage / cls.name / f.stem / f.name
        dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, dest)
        mapping[str(dest.relative_to(stage))] = str(f)
    for grp in sorted(d for d in cls.glob("*crossfile_*") if d.is_dir()):
        for f in sorted(grp.glob("*.go")):                   # groups already share one package
            dest = stage / cls.name / grp.name / f.name
            dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, dest)
            mapping[str(dest.relative_to(stage))] = str(f)
json.dump(mapping, open(out / "gostage-map.json", "w"))
print(f"    staged {len(mapping)} Go files")
PY
    (cd "$OUT/gostage" && "$BIN/gosec" -fmt=sarif -out="$OUT/gosec-go.raw.json" -no-fail ./... \
        > /dev/null 2>&1) || true
    remap gosec go "$OUT/gosec-go.raw.json" "$OUT/gostage-map.json"
else
    echo "==> gosec not installed — skipping Go"
fi

CODEQL="$REPO_ROOT/.scanners/codeql/codeql"
if [[ -x "$CODEQL" ]]; then
    echo "==> codeql (c, cpp, java, python)"
    "$CODEQL" database create "$OUT/codeql-db-c" --language=cpp --source-root=corpus/c --build-mode=none --overwrite --quiet 2>/dev/null || true
    "$CODEQL" database analyze "$OUT/codeql-db-c" cpp-security-and-quality.qls --format=sarif-latest --output="$OUT/codeql-c.raw.sarif.json" --threads=0 --quiet 2>/dev/null || true
    remap codeql c "$OUT/codeql-c.raw.sarif.json"

    "$CODEQL" database create "$OUT/codeql-db-cpp" --language=cpp --source-root=corpus/cpp --build-mode=none --overwrite --quiet 2>/dev/null || true
    "$CODEQL" database analyze "$OUT/codeql-db-cpp" cpp-security-and-quality.qls --format=sarif-latest --output="$OUT/codeql-cpp.raw.sarif.json" --threads=0 --quiet 2>/dev/null || true
    remap codeql cpp "$OUT/codeql-cpp.raw.sarif.json"

    "$CODEQL" database create "$OUT/codeql-db-java" --language=java --source-root=corpus/java --build-mode=none --overwrite --quiet 2>/dev/null || true
    "$CODEQL" database analyze "$OUT/codeql-db-java" java-security-and-quality.qls --format=sarif-latest --output="$OUT/codeql-java.raw.sarif.json" --threads=0 --quiet 2>/dev/null || true
    remap codeql java "$OUT/codeql-java.raw.sarif.json"

    "$CODEQL" database create "$OUT/codeql-db-python" --language=python --source-root=corpus/python --overwrite --quiet 2>/dev/null || true
    "$CODEQL" database analyze "$OUT/codeql-db-python" python-security-extended.qls --format=sarif-latest --output="$OUT/codeql-python.raw.sarif.json" --threads=0 --quiet 2>/dev/null || true
    remap codeql python "$OUT/codeql-python.raw.sarif.json"

    # build-mode=none works for C# without a system dotnet install — the bundled CodeQL CLI
    # downloads its own portable .NET SDK on first use. But with no NuGet feed reachable and no
    # real build, most of the security-and-quality suite's taint queries need type resolution
    # they can't get; only its build-independent code-quality queries fire (see
    # docs/SCANNER_COMPARISON.md).
    "$CODEQL" database create "$OUT/codeql-db-csharp" --language=csharp --source-root=corpus/csharp --build-mode=none --overwrite --quiet 2>/dev/null || true
    "$CODEQL" database analyze "$OUT/codeql-db-csharp" csharp-security-and-quality.qls --format=sarif-latest --output="$OUT/codeql-csharp.raw.sarif.json" --threads=0 --quiet 2>/dev/null || true
    remap codeql csharp "$OUT/codeql-csharp.raw.sarif.json"
fi

FLOWSCOPE_DIR="${FLOWSCOPE_DIR:-$REPO_ROOT/../flowscope}"
FLOWSCOPE_BIN="${FLOWSCOPE_BIN:-$FLOWSCOPE_DIR/target/release/flowscope}"
if [[ -x "$FLOWSCOPE_BIN" || -x "$BIN/flowscope" ]]; then
    FLOW_EXE="$FLOWSCOPE_BIN"
    [[ -x "$BIN/flowscope" ]] && FLOW_EXE="$BIN/flowscope"
    echo "==> flowscope (python)"
    if [[ -d "$FLOWSCOPE_DIR" ]]; then
        ln -sfn "$REPO_ROOT/corpus" "$FLOWSCOPE_DIR/corpus" 2>/dev/null || true
        (cd "$FLOWSCOPE_DIR" && "$FLOW_EXE" scan corpus/python --output "$OUT/flowscope-python.sarif.json" >/dev/null 2>&1) || true
    else
        "$FLOW_EXE" scan "$REPO_ROOT/corpus/python" --output "$OUT/flowscope-python.sarif.json" >/dev/null 2>&1 || true
    fi
    cp "$OUT/flowscope-python.sarif.json" "$OUT/flowscope-python.remapped.sarif.json"
fi

echo
echo "================ results ================"
for pair in "flowscope python" "semgrep python" "semgrep go" "semgrep java" "semgrep csharp" "bandit python" "flawfinder c" "gosec go" "codeql c" "codeql cpp" "codeql java" "codeql python" "codeql csharp"; do
    report $pair
done
echo
echo "Raw + remapped SARIF in $OUT"
