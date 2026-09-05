# Quickstart: Validating the Rust Synthetic Vulnerability Corpus

This is a runnable validation guide, not an implementation walkthrough — it proves a completed
Rust corpus satisfies this feature's success criteria. Full field definitions live in
[data-model.md](./data-model.md); CLI details live in
[contracts/cli-generate-rust-addendum.md](./contracts/cli-generate-rust-addendum.md) and
`001-java-go-python-corpus/contracts/cli-evaluate.md` (unchanged). See
`001-java-go-python-corpus/quickstart.md` for the baseline steps this guide mirrors.

## Prerequisites

- Python 3.11 on `PATH` (for `tools/generate_gold.py` and `tools/evaluate_scanner.py`) — the only
  toolchain this repository's own validation needs (research.md #1: no Rust compiler is required
  to generate or self-validate the gold file, matching how Java/Go samples are never compiled by
  this repository's own tests today).
- A completed `corpus/rust/` tree (see
  [contracts/corpus-layout.md](../001-java-go-python-corpus/contracts/corpus-layout.md)).
- Java, Go, and Python corpora already at full coverage (`corpus/STATUS.md`), per the
  constitution's rollout prerequisite.

## 1. Regenerate gold findings from source markers

```bash
python tools/generate_gold.py --language rust
```

**Expected outcome**: `corpus/rust/gold.sarif.json` is (re)written. Running this command twice in
a row with no source changes MUST produce a byte-identical file:

```bash
git diff --exit-code corpus/rust/gold.sarif.json
```

## 2. Run the self-consistency check (SC-001)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/rust/gold.sarif.json \
  --scanner corpus/rust/gold.sarif.json
```

**Expected outcome**: `Precision` and `Recall` both `1.0`, `False_Positives` and
`False_Negatives` both `0`, `True_Positives` equal to the corpus's total marker count (projected
~46-49 findings across 23 classes at 2 variants each, plus any classes flagged
`needs_3rd_variant` — exact count finalized in `corpus/TAXONOMY.md`).

## 3. Confirm the memory-safety classes are present and reasoned (SC-003, FR-003)

```bash
grep -A1 "CWE-787\|CWE-125\|CWE-416\|CWE-119" corpus/TAXONOMY.md
```

**Expected outcome**: All four rows have a Rust column value and a non-empty reasoning note (three
`yes`, one `omitted` — research.md #4) — none silently blank or copied verbatim from Java/Go/
Python's own reasoning without a Rust-specific justification.

## 4. Confirm negative samples are exercised in general (SC-006)

Point the harness at a scanner output that (incorrectly) flags every Rust sample, including
negatives, to confirm the harness counts a false positive when one is fed to it — the same general
check `001` already runs per language:

```bash
python tools/evaluate_scanner.py \
  --gold corpus/rust/gold.sarif.json \
  --scanner tests/fixtures/rust_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0` — proving negative samples aren't inert files the
harness silently ignores. This is a broader, class-agnostic check than step 5 below; it flags every
sample regardless of whether `unsafe` is involved. Requires
`tests/fixtures/rust_over_flagging_scanner.sarif.json`, mirroring
`tests/fixtures/java_over_flagging_scanner.sarif.json`'s existing pattern.

## 5. Confirm false-positive discipline at the safe/`unsafe` boundary (SC-007)

Point the harness at a scanner output that (incorrectly) flags every `unsafe` block in the corpus
regardless of context, to confirm the harness counts a false positive specifically on the
Unsafe-Boundary Negative Samples (`data-model.md`):

```bash
python tools/evaluate_scanner.py \
  --gold corpus/rust/gold.sarif.json \
  --scanner tests/fixtures/rust_unsafe_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0`, attributable to the negative samples for CWE-787,
CWE-125, CWE-416, CWE-476, CWE-362, CWE-502, and CWE-094 (the classes flagged
`requires_unsafe_boundary_negative: true`) — confirming a scanner cannot score well on these
classes merely by treating every `unsafe` block as a finding.

## 6. Confirm reviewer discoverability (SC-002)

Pick any `corpus/rust/cwe-*/` directory at random. A reviewer should be able to name its
vulnerability class and find its gold entry in `gold.sarif.json` (by matching `uri`) in well under
2 minutes, using only the directory name and file listing.

## 7. Scanner integrator smoke test (SC-005)

Run any real, installed Rust-capable SAST scanner against `corpus/rust/`, producing its own SARIF
output, then:

```bash
python tools/evaluate_scanner.py \
  --gold corpus/rust/gold.sarif.json \
  --scanner /path/to/real_scanner_output.sarif.json
```

**Expected outcome**: The command runs to completion and prints a precision/recall/F1 report
without any corpus-specific flags or code changes — the existing, unmodified harness consumes the
Rust corpus exactly as it already consumes Java/Go/Python's.
