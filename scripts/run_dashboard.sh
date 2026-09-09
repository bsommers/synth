#!/usr/bin/env bash
# Turnkey SAST Benchmark & Corpus Dashboard Runner
# Automatically detects the virtual environment and generates interactive dashboards.
#
# Usage:
#   ./run_dashboard.sh [preset | options]
#
# Presets:
#   corpus      Generate 8-language corpus baseline dashboard (dashboard_corpus.html)
#   python      Generate multi-scanner Python comparison dashboard (dashboard_python.html)
#   go          Generate Go comparison dashboard (dashboard_go.html)
#   java        Generate Java comparison dashboard (dashboard_java.html)
#   c           Generate C comparison dashboard (dashboard_c.html)
#   cpp         Generate C++ comparison dashboard (dashboard_cpp.html)
#   javascript  Generate JavaScript comparison dashboard (dashboard_javascript.html)
#   sanitizers  Run sanitizer false-positive resistance evaluation
#   all         Generate all benchmark & corpus dashboards
#   help        Show this help message
#
# Custom invocation:
#   ./run_dashboard.sh --gold corpus/python/gold.sarif.json --scanner Flowscope=.scanners/out/flowscope-python.sarif.json -o custom.html

set -euo pipefail

# Resolve repository root across symlinks
SOURCE="${BASH_SOURCE[0]}"
while [[ -h "$SOURCE" ]]; do
    DIR="$(cd -P "$(dirname "$SOURCE")" && pwd)"
    SOURCE="$(readlink "$SOURCE")"
    [[ $SOURCE != /* ]] && SOURCE="$DIR/$SOURCE"
done
SCRIPT_DIR="$(cd -P "$(dirname "$SOURCE")" && pwd)"

if [[ -f "$SCRIPT_DIR/tools/generate_dashboard.py" ]]; then
    REPO_ROOT="$SCRIPT_DIR"
elif [[ -f "$SCRIPT_DIR/../tools/generate_dashboard.py" ]]; then
    REPO_ROOT="$(cd -P "$SCRIPT_DIR/.." && pwd)"
else
    REPO_ROOT="$(pwd)"
fi

cd "$REPO_ROOT"
OUT="$REPO_ROOT/.scanners/out"

# Auto-detect Python binary
PYTHON=""
if [[ -x "$REPO_ROOT/.venv/bin/python" ]]; then
    PYTHON="$REPO_ROOT/.venv/bin/python"
elif [[ -x "$REPO_ROOT/.scanners/venv/bin/python" ]]; then
    PYTHON="$REPO_ROOT/.scanners/venv/bin/python"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON="$(command -v python3)"
elif command -v python >/dev/null 2>&1; then
    PYTHON="$(command -v python)"
else
    echo "Error: No Python executable found. Please install Python 3.8+." >&2
    exit 1
fi

show_help() {
    cat <<EOF
Synth Benchmark Dashboard Generator
Python executable: $PYTHON

Usage:
  $0 [command]

Available Commands:
  corpus       Generate full 8-language corpus baseline dashboard
                 -> dashboard_corpus.html
  python       Generate Python comparison dashboard (Flowscope, Bandit, Semgrep, CodeQL)
                 -> dashboard_python.html
  go           Generate Go comparison dashboard (Gosec, Semgrep)
                 -> dashboard_go.html
  java         Generate Java comparison dashboard (Semgrep, CodeQL)
                 -> dashboard_java.html
  c            Generate C comparison dashboard (Flawfinder, CodeQL)
                 -> dashboard_c.html
  cpp          Generate C++ evaluation dashboard (CodeQL)
                 -> dashboard_cpp.html
  javascript   Generate JavaScript comparison dashboard (Semgrep, CodeQL)
                 -> dashboard_javascript.html
  sanitizers   Evaluate sanitizer defensive guard resistance (FP avoidance)
  all          Generate all HTML dashboards (corpus + python + go + java + c + cpp + javascript)
  help         Show this help guide

Any arguments starting with '--' will be forwarded directly to tools/generate_dashboard.py.
EOF
}

resolve_dest() {
    local p="$1"
    if [[ "$p" = /* ]]; then
        echo "$p"
    else
        echo "$REPO_ROOT/$p"
    fi
}

cmd_corpus() {
    local dest="${1:-dashboard_corpus.html}"
    local full_dest="$(resolve_dest "$dest")"
    echo "==> Generating Corpus Baseline Dashboard..."
    "$PYTHON" tools/generate_dashboard.py --corpus-summary -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_python() {
    local dest="${1:-dashboard_python.html}"
    local full_dest="$(resolve_dest "$dest")"
    local scanners=()
    [[ -f "$OUT/flowscope-python.sarif.json" ]] && scanners+=("Flowscope=$OUT/flowscope-python.sarif.json")
    [[ -f "$OUT/bandit-python.remapped.sarif.json" ]] && scanners+=("Bandit=$OUT/bandit-python.remapped.sarif.json")
    [[ -f "$OUT/semgrep-python.remapped.sarif.json" ]] && scanners+=("Semgrep=$OUT/semgrep-python.remapped.sarif.json")
    [[ -f "$OUT/codeql-python.remapped.sarif.json" ]] && scanners+=("CodeQL=$OUT/codeql-python.remapped.sarif.json")

    if [[ ${#scanners[@]} -eq 0 ]]; then
        echo "Error: No Python scanner SARIF files found in $OUT." >&2
        echo "Run ./scripts/run_scanners.sh first." >&2
        exit 1
    fi

    echo "==> Generating Python SAST Benchmark Dashboard (${#scanners[@]} scanners)..."
    "$PYTHON" tools/generate_dashboard.py \
        --gold corpus/python/gold.sarif.json \
        --scanner "${scanners[@]}" \
        --title "Python SAST Benchmark: Multi-Scanner Comparison" \
        -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_go() {
    local dest="${1:-dashboard_go.html}"
    local full_dest="$(resolve_dest "$dest")"
    local scanners=()
    [[ -f "$OUT/gosec-go.remapped.sarif.json" ]] && scanners+=("Gosec=$OUT/gosec-go.remapped.sarif.json")
    [[ -f "$OUT/semgrep-go.remapped.sarif.json" ]] && scanners+=("Semgrep=$OUT/semgrep-go.remapped.sarif.json")

    if [[ ${#scanners[@]} -eq 0 ]]; then
        echo "Error: No Go scanner SARIF files found in $OUT." >&2
        echo "Run ./scripts/run_scanners.sh first." >&2
        exit 1
    fi

    echo "==> Generating Go SAST Benchmark Dashboard (${#scanners[@]} scanners)..."
    "$PYTHON" tools/generate_dashboard.py \
        --gold corpus/go/gold.sarif.json \
        --scanner "${scanners[@]}" \
        --title "Go SAST Benchmark: Multi-Scanner Comparison" \
        -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_java() {
    local dest="${1:-dashboard_java.html}"
    local full_dest="$(resolve_dest "$dest")"
    local scanners=()
    [[ -f "$OUT/semgrep-java.remapped.sarif.json" ]] && scanners+=("Semgrep=$OUT/semgrep-java.remapped.sarif.json")
    [[ -f "$OUT/codeql-java.remapped.sarif.json" ]] && scanners+=("CodeQL=$OUT/codeql-java.remapped.sarif.json")

    if [[ ${#scanners[@]} -eq 0 ]]; then
        echo "Error: No Java scanner SARIF files found in $OUT." >&2
        echo "Run ./scripts/run_scanners.sh first." >&2
        exit 1
    fi

    echo "==> Generating Java SAST Benchmark Dashboard (${#scanners[@]} scanners)..."
    "$PYTHON" tools/generate_dashboard.py \
        --gold corpus/java/gold.sarif.json \
        --scanner "${scanners[@]}" \
        --title "Java SAST Benchmark: Multi-Scanner Comparison" \
        -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_c() {
    local dest="${1:-dashboard_c.html}"
    local full_dest="$(resolve_dest "$dest")"
    local scanners=()
    [[ -f "$OUT/flawfinder-c.remapped.sarif.json" ]] && scanners+=("Flawfinder=$OUT/flawfinder-c.remapped.sarif.json")
    [[ -f "$OUT/codeql-c.remapped.sarif.json" ]] && scanners+=("CodeQL=$OUT/codeql-c.remapped.sarif.json")

    if [[ ${#scanners[@]} -eq 0 ]]; then
        echo "Error: No C scanner SARIF files found in $OUT." >&2
        echo "Run ./scripts/run_scanners.sh first." >&2
        exit 1
    fi

    echo "==> Generating C SAST Benchmark Dashboard (${#scanners[@]} scanners)..."
    "$PYTHON" tools/generate_dashboard.py \
        --gold corpus/c/gold.sarif.json \
        --scanner "${scanners[@]}" \
        --title "C SAST Benchmark: Multi-Scanner Comparison" \
        -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_cpp() {
    local dest="${1:-dashboard_cpp.html}"
    local full_dest="$(resolve_dest "$dest")"
    local scanners=()
    [[ -f "$OUT/codeql-cpp.remapped.sarif.json" ]] && scanners+=("CodeQL=$OUT/codeql-cpp.remapped.sarif.json")

    if [[ ${#scanners[@]} -eq 0 ]]; then
        echo "Error: No C++ scanner SARIF files found in $OUT." >&2
        echo "Run ./scripts/run_scanners.sh first." >&2
        exit 1
    fi

    echo "==> Generating C++ SAST Benchmark Dashboard (${#scanners[@]} scanners)..."
    "$PYTHON" tools/generate_dashboard.py \
        --gold corpus/cpp/gold.sarif.json \
        --scanner "${scanners[@]}" \
        --title "C++ SAST Benchmark: CodeQL" \
        -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_javascript() {
    local dest="${1:-dashboard_javascript.html}"
    local full_dest="$(resolve_dest "$dest")"
    local scanners=()
    [[ -f "$OUT/semgrep-javascript.remapped.sarif.json" ]] && scanners+=("Semgrep=$OUT/semgrep-javascript.remapped.sarif.json")
    [[ -f "$OUT/codeql-javascript.remapped.sarif.json" ]] && scanners+=("CodeQL=$OUT/codeql-javascript.remapped.sarif.json")

    if [[ ${#scanners[@]} -eq 0 ]]; then
        echo "Error: No JavaScript scanner SARIF files found in $OUT." >&2
        echo "Run ./scripts/run_scanners.sh first." >&2
        exit 1
    fi

    echo "==> Generating JavaScript SAST Benchmark Dashboard (${#scanners[@]} scanners)..."
    "$PYTHON" tools/generate_dashboard.py \
        --gold corpus/javascript/gold.sarif.json \
        --scanner "${scanners[@]}" \
        --title "JavaScript SAST Benchmark: Multi-Scanner Comparison" \
        -o "$full_dest"
    echo ""
    echo "Dashboard ready:"
    echo "  File: $full_dest"
    echo "  Open: file://$full_dest"
}

cmd_sanitizers() {
    shift 1 2>/dev/null || true
    local target="${1:-$OUT/flowscope-python.sarif.json}"
    if [[ ! -f "$target" ]]; then
        echo "Error: Target SARIF file not found: $target" >&2
        echo "Provide a valid SARIF path: ./run_dashboard.sh sanitizers path/to/scanner.sarif" >&2
        exit 1
    fi
    echo "==> Evaluating Sanitizer Resistance on: $target"
    "$PYTHON" tools/evaluate_sanitizers.py --scanner "$target"
}

cmd_all() {
    echo "=========================================================="
    echo "  Generating All Benchmark & Corpus Dashboards"
    echo "=========================================================="
    cmd_corpus "dashboard_corpus.html"
    echo ""
    cmd_python "dashboard_python.html"
    echo ""
    cmd_go "dashboard_go.html"
    echo ""
    cmd_java "dashboard_java.html"
    echo ""
    cmd_c "dashboard_c.html"
    echo ""
    cmd_cpp "dashboard_cpp.html"
    echo ""
    if [[ -f "$OUT/semgrep-javascript.remapped.sarif.json" || -f "$OUT/codeql-javascript.remapped.sarif.json" ]]; then
        cmd_javascript "dashboard_javascript.html"
        echo ""
    fi
    echo "=========================================================="
    echo "  All dashboards successfully generated in $REPO_ROOT:"
    echo "    - dashboard_corpus.html"
    echo "    - dashboard_python.html"
    echo "    - dashboard_go.html"
    echo "    - dashboard_java.html"
    echo "    - dashboard_c.html"
    echo "    - dashboard_cpp.html"
    [[ -f "dashboard_javascript.html" ]] && echo "    - dashboard_javascript.html"
    echo "=========================================================="
}

# Main command dispatcher
ACTION="${1:-}"

case "$ACTION" in
    ""|help|-h|--help)
        show_help
        ;;
    corpus)
        shift
        cmd_corpus "$@"
        ;;
    python)
        shift
        cmd_python "$@"
        ;;
    go)
        shift
        cmd_go "$@"
        ;;
    java)
        shift
        cmd_java "$@"
        ;;
    c)
        shift
        cmd_c "$@"
        ;;
    cpp)
        shift
        cmd_cpp "$@"
        ;;
    javascript)
        shift
        cmd_javascript "$@"
        ;;
    sanitizers)
        cmd_sanitizers "$@"
        ;;
    all)
        cmd_all
        ;;
    *)
        # Forward custom arguments directly to generate_dashboard.py
        "$PYTHON" tools/generate_dashboard.py "$@"
        ;;
esac
