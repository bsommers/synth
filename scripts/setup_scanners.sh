#!/usr/bin/env bash
# Install the third-party scanners used to benchmark this corpus, into .scanners/ (gitignored).
#
# These are NOT dependencies of this project — the harness itself is Python-stdlib-only. They exist
# so the measurements in docs/SCANNER_COMPARISON.md can be reproduced without hunting for versions.
#
# Idempotent: safe to re-run. Skips anything already present.
#
#   ./scripts/setup_scanners.sh          # install what's missing
#   ./scripts/setup_scanners.sh --force  # rebuild the venv from scratch
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCANNERS="$REPO_ROOT/.scanners"
VENV="$SCANNERS/venv"
BIN="$SCANNERS/bin"

# Pinned to the versions the recorded measurements were taken with. Bump deliberately: a version
# change moves the numbers in docs/SCANNER_COMPARISON.md.
SEMGREP_VERSION="1.176.1"
BANDIT_VERSION="1.9.4"
FLAWFINDER_VERSION="2.0.20"

if [[ "${1:-}" == "--force" ]]; then
    echo "==> removing $SCANNERS"
    rm -rf "$SCANNERS"
fi

mkdir -p "$BIN"

if [[ ! -x "$VENV/bin/python" ]]; then
    echo "==> creating venv at $VENV"
    python3 -m venv "$VENV"
fi

echo "==> installing Python scanners (semgrep, bandit, flawfinder)"
"$VENV/bin/pip" install -q --disable-pip-version-check \
    "semgrep==$SEMGREP_VERSION" "bandit==$BANDIT_VERSION" "flawfinder==$FLAWFINDER_VERSION"

if [[ ! -x "$BIN/gosec" ]]; then
    if command -v go > /dev/null 2>&1; then
        echo "==> installing gosec via go install"
        GOBIN="$BIN" go install github.com/securego/gosec/v2/cmd/gosec@latest
    else
        echo "!!  no Go toolchain found — skipping gosec (Go measurements will be unavailable)"
    fi
fi

CODEQL_VERSION="2.26.4"
CODEQL_DIR="$SCANNERS/codeql"
if [[ ! -x "$CODEQL_DIR/codeql" ]]; then
    echo "==> downloading and installing CodeQL bundle ($CODEQL_VERSION)"
    curl -sL "https://github.com/github/codeql-action/releases/download/codeql-bundle-v${CODEQL_VERSION}/codeql-bundle-linux64.tar.gz" -o "$SCANNERS/codeql-bundle.tar.gz"
    tar -xzf "$SCANNERS/codeql-bundle.tar.gz" -C "$SCANNERS/"
    rm -f "$SCANNERS/codeql-bundle.tar.gz"
fi

echo
echo "==> installed:"
"$VENV/bin/semgrep" --version 2>/dev/null    | sed 's/^/    semgrep    /'
"$VENV/bin/bandit" --version 2>/dev/null | head -1 | sed 's/^/    /'
"$VENV/bin/flawfinder" --version 2>/dev/null | sed 's/^/    flawfinder /'
[[ -x "$BIN/gosec" ]] && echo "    gosec      $("$BIN/gosec" --version 2>&1 | grep -i version | head -1)"
[[ -x "$CODEQL_DIR/codeql" ]] && echo "    codeql     $("$CODEQL_DIR/codeql" version --format=terse 2>/dev/null || echo "$CODEQL_VERSION")"
echo
echo "Next: ./scripts/run_scanners.sh"

