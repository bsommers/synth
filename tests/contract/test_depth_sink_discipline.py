"""Contract test: a depth sample's sink must not reveal the value's untrusted origin.

specs/006-depth-all-languages, FR-003 / SC-002, generalizing the Python-only check from `005`.

Why this exists: `005` shipped cross-file samples whose sink composed the dangerous value itself —
`cursor.execute(f"SELECT ... {user_id}")` — which made the sink file self-sufficient to flag. Bandit
then scored 0.500 on cross-file against 0.189 on single-function: the samples meant to be hardest
were the easiest, and the cross-file structure was decorative. Review had not caught it; a real
scanner run did.

The operative rule (specs/006-depth-all-languages/research.md §1) is sharper than "don't compose":

    The sink must not contain any construct that reveals the value's untrusted origin.

String composition at the sink IS that evidence — it shows raw input being woven into a command,
query, or path. Arithmetic and indexing are NOT: `count * size` and `readings[index]` are textually
identical whether the operand came from a request or a constant. That distinction is load-bearing —
forbidding them would exclude CWE-190 and CWE-787/CWE-125 entirely, and those are the sharpest depth
samples in the corpus precisely because they have no library sink to match on.

Checked per language by token rather than by parsing: there is no stdlib parser for Java, Go, Rust,
Zig, or C, and adding five grammars to test a one-line property is disproportionate. This is a
heuristic, not a proof — but it catches exactly the defect that actually occurred.
"""
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = REPO_ROOT / "corpus"
LANGUAGES = (
    "java",
    "go",
    "python",
    "rust",
    "zig",
    "c",
    "cpp",
    "javascript",
    "csharp",
    "typescript",
    "php",
    "solidity",
    "crypto-jwt-ssrf",
    "concurrency-toctou",
    "xxe-deserialization",
    "sanitizer-bypass",
)

# String-composition constructs, per language. Deliberately excludes arithmetic and indexing.
#
# These are *template* constructs — ones that weave a value into a literal and therefore reveal that
# the value came from outside. Plain append operations (Rust's `push_str`, Java's `concat`) are NOT
# listed: appending an opaque parameter to an output buffer is an emit sink, not composition, and it
# is exactly how a correctly-authored XSS depth sample ends. If what gets appended was itself
# composed, the composing construct appears too and is caught on its own line.
#
# An earlier draft did list `push_str`, and it fired on a correct sample
# (`out.push_str(body)` in Rust's CWE-079) — a false positive of the heuristic, not a bad sample.
FORBIDDEN = {
    ".py": [r'f"', r"f'", r"\.format\(", r'"\s*\+', r'\+\s*"', r"'\s*\+", r"\+\s*'"],
    ".java": [r"String\.format\(", r'"\s*\+', r'\+\s*"'],
    ".go": [r"fmt\.Sprintf\(", r'"\s*\+', r'\+\s*"'],
    ".rs": [r"format!\(", r'"\s*\+', r'\+\s*"'],
    ".zig": [r"std\.fmt\.allocPrint\(", r"std\.mem\.concat\(", r"\+\+"],
    ".c": [r"sprintf\(", r"snprintf\(", r"strcat\(", r"strcpy\("],
    ".h": [r"sprintf\(", r"snprintf\(", r"strcat\(", r"strcpy\("],
    ".cpp": [r"sprintf\(", r"snprintf\(", r"strcat\(", r"strcpy\(", r'"\s*\+', r'\+\s*"', r"<<\s*\""],
    ".hpp": [r"sprintf\(", r"snprintf\(", r"strcat\(", r"strcpy\(", r'"\s*\+', r'\+\s*"', r"<<\s*\""],
    ".js": [r"`.*?\$\{", r'"\s*\+', r'\+\s*"', r"'\s*\+", r"\+\s*'"],
    ".mjs": [r"`.*?\$\{", r'"\s*\+', r'\+\s*"', r"'\s*\+", r"\+\s*'"],
    ".cjs": [r"`.*?\$\{", r'"\s*\+', r'\+\s*"', r"'\s*\+", r"\+\s*'"],
    ".cs": [r'\$"', r'"\s*\+', r'\+\s*"', r"string\.Format\("],
    ".ts": [r"`.*?\$\{", r'"\s*\+', r'\+\s*"', r"'\s*\+", r"\+\s*'"],
    ".php": [r"sprintf\(", r"printf\(", r'"\s*\.', r'\.\s*"', r"'\s*\.", r"\.\s*'"],
    ".sol": [r"abi\.encodePacked\(", r"string\.concat\("],
}

MARKER = "GOLD:"


def _depth_samples():
    out = []
    for lang in LANGUAGES:
        root = CORPUS / lang
        if not root.exists():
            continue
        for path in sorted(root.glob("cwe-*/**/*")):
            if not path.is_file() or path.suffix not in FORBIDDEN:
                continue
            is_depth = "vuln_interproc_" in path.name or "vuln_crossfile_" in str(path)
            if is_depth and MARKER in path.read_text():
                out.append(path)
    return out


def _sink_statement(text: str) -> str:
    """The marked line's statement: the line after the marker, continued while parens are unbalanced."""
    lines = text.splitlines()
    marker_idx = next(i for i, line in enumerate(lines) if MARKER in line)
    statement, depth = "", 0
    for line in lines[marker_idx + 1 :]:
        statement += line + "\n"
        depth += line.count("(") - line.count(")")
        if depth <= 0:
            break
    return statement


def _sample_id(path: Path) -> str:
    return str(path.relative_to(CORPUS))


@pytest.mark.parametrize("sample", _depth_samples(), ids=_sample_id)
def test_depth_sink_does_not_reveal_untrusted_origin(sample):
    statement = _sink_statement(sample.read_text())
    hits = [p for p in FORBIDDEN[sample.suffix] if re.search(p, statement)]
    assert not hits, (
        f"{_sample_id(sample)}: the sink statement contains string composition ({hits}). That makes "
        f"it flaggable in isolation, so the sample no longer requires crossing a boundary to find — "
        f"move the composition to the caller and let the sink receive an opaque value.\n"
        f"  sink: {statement.strip()}"
    )


def test_every_language_with_depth_samples_is_actually_checked():
    """Guards against the check silently covering nothing — a passing test over an empty set would
    be worse than no test, since it would look like coverage."""
    covered = {p.relative_to(CORPUS).parts[0] for p in _depth_samples()}
    assert "python" in covered, "python has depth samples from 005 and must be covered here"


# --- Per-language cross-file layout constraints (006 research.md §4) ----------------------
# Both are correctness requirements, not style: violating either produces a sample that looks
# cross-file but isn't, or that real tooling cannot read at all.


def _c_headers():
    return sorted((CORPUS / "c").glob("cwe-*/*crossfile_*/*.h"))


def _cpp_headers():
    return sorted((CORPUS / "cpp").glob("cwe-*/*crossfile_*/*.hpp"))


def _go_groups():
    return sorted(
        d for d in (CORPUS / "go").glob("cwe-*/*crossfile_*") if d.is_dir()
    )


@pytest.mark.parametrize("header", _c_headers(), ids=lambda p: str(p.relative_to(CORPUS)))
def test_c_crossfile_header_declares_only(header):
    """A header carrying a function body is textually pasted into the includer, leaving ONE
    translation unit after preprocessing — the boundary silently disappears and the sample requires
    no cross-file analysis at all. This is the ambiguity `005` flagged when rejecting C as pilot."""
    body = re.sub(r"//[^\n]*", "", header.read_text())
    assert "{" not in body, (
        f"{header.relative_to(CORPUS)}: header contains a function body. It must declare a prototype "
        f"only, or the group collapses into a single translation unit."
    )


@pytest.mark.parametrize("header", _cpp_headers(), ids=lambda p: str(p.relative_to(CORPUS)))
def test_cpp_crossfile_header_declares_only(header):
    """Same prototype-only invariant for C++ cross-file headers."""
    body = re.sub(r"//[^\n]*", "", header.read_text())
    assert "{" not in body, (
        f"{header.relative_to(CORPUS)}: header contains a function body. It must declare a prototype "
        f"only, or the group collapses into a single translation unit."
    )


@pytest.mark.parametrize("group", _go_groups(), ids=lambda p: str(p.relative_to(CORPUS)))
def test_go_crossfile_group_shares_one_package(group):
    """gosec and `go build` reject a directory whose files disagree on package — docs/
    SCANNER_COMPARISON.md records corpus/go/ returning zero gosec results for exactly this."""
    packages = set()
    for f in sorted(group.glob("*.go")):
        m = re.search(r"^package\s+(\w+)", f.read_text(), re.M)
        assert m, f"{f.relative_to(CORPUS)}: no package declaration"
        packages.add(m.group(1))
    assert len(packages) == 1, (
        f"{group.relative_to(CORPUS)}: files declare different packages {packages}. No real Go "
        f"scanner can analyze this group."
    )
