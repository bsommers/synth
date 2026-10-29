#!/usr/bin/env bash
# Turnkey Static Site & Benchmark Dashboard Packaging Script
# Compiles index.html, language dashboards, and metric badges for GitHub Pages deployment.
#
# See specs/015-ci-benchmark-matrix/spec.md.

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

ORIG_PWD="$(pwd)"
cd "$REPO_ROOT"

# Auto-detect Python executable
PYTHON="${PYTHON:-}"
if [[ -z "$PYTHON" ]]; then
    if command -v python3 >/dev/null 2>&1; then
        PYTHON="$(command -v python3)"
    elif command -v python >/dev/null 2>&1; then
        PYTHON="$(command -v python)"
    elif [[ -x "$REPO_ROOT/.venv/bin/python" ]]; then
        PYTHON="$REPO_ROOT/.venv/bin/python"
    elif [[ -x "$REPO_ROOT/.scanners/venv/bin/python" ]]; then
        PYTHON="$REPO_ROOT/.scanners/venv/bin/python"
    else
        echo "Error: No Python executable found. Please install Python 3.8+." >&2
        exit 1
    fi
fi

show_help() {
    cat <<EOF
Synth Static Site & Benchmark Dashboard Builder

Usage:
  $(basename "$0") [options]

Options:
  --output-dir <DIR>, -o <DIR>  Output directory for the static site (default: site)
  --corpus-dir <DIR>            Corpus directory path (default: corpus)
  --scanners-dir <DIR>          Scanners output directory path (default: .scanners/out)
  -h, --help                    Display this help message and exit 0

Description:
  Builds the static documentation and benchmark site:
    1. Creates output directory structure (<output-dir>/ and <output-dir>/badges/)
    2. Generates multi-language global corpus dashboard (<output-dir>/dashboard.html)
    and publishes the pages/ landing page as <output-dir>/index.html
    3. Generates per-language comparison dashboards (<output-dir>/dashboard_<lang>.html)
       when scanner results are present in <scanners-dir>
    4. Generates metric and corpus badges (<output-dir>/badges/)
EOF
}

OUTPUT_DIR=""
CORPUS_DIR=""
SCANNERS_DIR=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        -h|--help)
            show_help
            exit 0
            ;;
        --output-dir)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        --output-dir=*)
            OUTPUT_DIR="${1#*=}"
            shift 1
            ;;
        -o)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        -o=*)
            OUTPUT_DIR="${1#*=}"
            shift 1
            ;;
        --corpus-dir)
            CORPUS_DIR="$2"
            shift 2
            ;;
        --corpus-dir=*)
            CORPUS_DIR="${1#*=}"
            shift 1
            ;;
        --scanners-dir)
            SCANNERS_DIR="$2"
            shift 2
            ;;
        --scanners-dir=*)
            SCANNERS_DIR="${1#*=}"
            shift 1
            ;;
        *)
            echo "Error: Unknown argument: $1" >&2
            echo "Run $0 --help for usage information." >&2
            exit 1
            ;;
    esac
done

resolve_path() {
    local p="$1"
    local default_base="$2"
    if [[ -z "$p" ]]; then
        echo "$default_base"
    elif [[ "$p" = /* ]]; then
        echo "$p"
    else
        echo "$ORIG_PWD/$p"
    fi
}

OUTPUT_DIR="$(resolve_path "$OUTPUT_DIR" "$REPO_ROOT/site")"
CORPUS_DIR="$(resolve_path "$CORPUS_DIR" "$REPO_ROOT/corpus")"
SCANNERS_DIR="$(resolve_path "$SCANNERS_DIR" "$REPO_ROOT/.scanners/out")"

echo "=========================================================="
echo "  Building Synth Static Site Bundle"
echo "=========================================================="
echo "  Repo root:     $REPO_ROOT"
echo "  Python binary: $PYTHON"
echo "  Output dir:    $OUTPUT_DIR"
echo "  Corpus dir:    $CORPUS_DIR"
echo "  Scanners dir:  $SCANNERS_DIR"
echo "=========================================================="

# Step 1: Create directory hierarchy
mkdir -p "$OUTPUT_DIR/badges"

# Step 2: Generate global multi-language dashboard (index.html)
echo "==> Generating global multi-language dashboard: $OUTPUT_DIR/dashboard.html"
"$PYTHON" "$REPO_ROOT/tools/generate_dashboard.py" \
    --corpus-dir "$CORPUS_DIR" \
    --output-dir "$OUTPUT_DIR"

# Step 2b: Publish the landing page (pages/) at the site root; the dashboard moves to dashboard.html
mv "$OUTPUT_DIR/index.html" "$OUTPUT_DIR/dashboard.html"
cp "$REPO_ROOT/pages/index.html" "$REPO_ROOT/pages/logo.svg" "$REPO_ROOT/pages/favicon.svg" "$OUTPUT_DIR/"

# Step 3: Generate language-specific comparison dashboards if scanner outputs exist
LANGUAGES=("python" "javascript" "typescript" "php" "java" "go" "csharp" "solidity" "c" "cpp" "rust" "zig")

get_lang_title() {
    case "$1" in
        c) echo "C" ;;
        cpp) echo "C++" ;;
        csharp) echo "C#" ;;
        javascript) echo "JavaScript" ;;
        typescript) echo "TypeScript" ;;
        php) echo "PHP" ;;
        solidity) echo "Solidity" ;;
        python) echo "Python" ;;
        go) echo "Go" ;;
        java) echo "Java" ;;
        rust) echo "Rust" ;;
        zig) echo "Zig" ;;
        *) echo "$(echo "$1" | sed 's/.*/\u&/')" ;;
    esac
}

find_scanner_files() {
    local lang="$1"
    local scanners=()
    local known=(
        "Flowscope:flowscope"
        "Bandit:bandit"
        "Semgrep:semgrep"
        "CodeQL:codeql"
        "Flawfinder:flawfinder"
        "Gosec:gosec"
    )

    for entry in "${known[@]}"; do
        local display="${entry%%:*}"
        local prefix="${entry##*:}"
        local matched_file=""

        if [[ -f "$SCANNERS_DIR/${prefix}-${lang}.remapped.sarif.json" ]]; then
            matched_file="$SCANNERS_DIR/${prefix}-${lang}.remapped.sarif.json"
        elif [[ -f "$SCANNERS_DIR/${prefix}-${lang}.sarif.json" ]]; then
            matched_file="$SCANNERS_DIR/${prefix}-${lang}.sarif.json"
        fi

        if [[ -n "$matched_file" ]]; then
            scanners+=("${display}=${matched_file}")
        fi
    done

    # Detect any custom scanners matching *-<lang>.remapped.sarif.json or *-<lang>.sarif.json
    if [[ -d "$SCANNERS_DIR" ]]; then
        for f in "$SCANNERS_DIR"/*-"${lang}".remapped.sarif.json "$SCANNERS_DIR"/*-"${lang}".sarif.json; do
            [[ -f "$f" ]] || continue
            local already=false
            for existing in "${scanners[@]+"${scanners[@]}"}"; do
                if [[ "${existing#*=}" == "$f" ]]; then
                    already=true
                    break
                fi
            done
            if [[ "$already" == "false" ]]; then
                local fname
                fname="$(basename "$f")"
                local base="${fname%%-${lang}*}"
                local name
                name="$(echo "$base" | sed 's/.*/\u&/')"
                scanners+=("${name}=${f}")
            fi
        done
    fi

    if [[ ${#scanners[@]} -gt 0 ]]; then
        for s in "${scanners[@]}"; do
            echo "$s"
        done
    fi
}

for lang in "${LANGUAGES[@]}"; do
    gold_file="$CORPUS_DIR/$lang/gold.sarif.json"
    if [[ ! -f "$gold_file" ]]; then
        continue
    fi

    scanners=()
    while IFS= read -r line; do
        [[ -n "$line" ]] && scanners+=("$line")
    done < <(find_scanner_files "$lang")

    if [[ ${#scanners[@]} -gt 0 ]]; then
        lang_title="$(get_lang_title "$lang")"
        echo "==> Generating $lang comparison dashboard (${#scanners[@]} scanners)..."
        "$PYTHON" "$REPO_ROOT/tools/generate_dashboard.py" \
            --gold "$gold_file" \
            --scanner "${scanners[@]}" \
            --output "$OUTPUT_DIR/dashboard_${lang}.html" \
            --title "${lang_title} SAST Benchmark: Multi-Scanner Comparison"
    fi
done

# Step 4: Generate badges into $OUTPUT_DIR/badges
if [[ -f "$REPO_ROOT/tools/generate_badges.py" ]]; then
    echo "==> Generating metric badges into: $OUTPUT_DIR/badges"
    "$PYTHON" "$REPO_ROOT/tools/generate_badges.py" \
        --corpus-dir "$CORPUS_DIR" \
        --scanners-dir "$SCANNERS_DIR" \
        --output-dir "$OUTPUT_DIR/badges" \
        --format all
else
    echo "Notice: tools/generate_badges.py not found; badges directory initialized."
fi

echo "=========================================================="
echo "  Site bundle build complete: $OUTPUT_DIR"
echo "=========================================================="
