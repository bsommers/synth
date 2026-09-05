# Quickstart: Validating the Zig Synthetic Vulnerability Corpus

This is a runnable validation guide, not an implementation walkthrough — it proves a completed Zig
corpus satisfies this feature's success criteria. Full field definitions live in
[data-model.md](./data-model.md); CLI details live in
[contracts/cli-generate-zig-addendum.md](./contracts/cli-generate-zig-addendum.md) and
`001-java-go-python-corpus/contracts/cli-evaluate.md` (unchanged). See
`002-rust-corpus/quickstart.md` for the closest prior-language precedent this guide mirrors.

## Prerequisites

- Python 3.11 on `PATH` (for `tools/generate_gold.py` and `tools/evaluate_scanner.py`) — the only
  toolchain this repository's own validation needs (research.md #3: no Zig compiler is required).
- A completed `corpus/zig/` tree (see
  [contracts/corpus-layout.md](../001-java-go-python-corpus/contracts/corpus-layout.md)).
- Java, Go, Python, and Rust corpora already at full coverage (`corpus/STATUS.md`), per the
  constitution's rollout prerequisite.

## 1. Regenerate gold findings from source markers

```bash
python tools/generate_gold.py --language zig
```

**Expected outcome**: `corpus/zig/gold.sarif.json` is (re)written. Running this command twice in a
row with no source changes MUST produce a byte-identical file:

```bash
git diff --exit-code corpus/zig/gold.sarif.json
```

## 2. Run the self-consistency check (SC-001)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/zig/gold.sarif.json \
  --scanner corpus/zig/gold.sarif.json
```

**Expected outcome**: `Precision` and `Recall` both `1.0`, `False_Positives` and
`False_Negatives` both `0`, `True_Positives` equal to the corpus's total marker count (projected
~49 findings across 23 classes, matching Rust's own projected count).

## 3. Confirm the memory-safety classes are present and independently reasoned (SC-003, FR-003)

```bash
grep -A1 "CWE-787\|CWE-125\|CWE-416\|CWE-119" corpus/TAXONOMY.md
```

**Expected outcome**: All four rows have a Zig column value and a Zig-specific reasoning note
(research.md #5) — in particular, confirm CWE-416's Zig reasoning is *not* a copy of Rust's
`unsafe`-based reasoning, since Zig includes this class via a different, toggle-free mechanism.

## 4. Confirm negative samples are exercised in general (SC-006)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/zig/gold.sarif.json \
  --scanner tests/fixtures/zig_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0` — proving negative samples aren't inert files the
harness silently ignores.

## 5. Confirm false-positive discipline at Zig's safety boundary (SC-007)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/zig/gold.sarif.json \
  --scanner tests/fixtures/zig_safety_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0`, attributable *only* to the Safety-Boundary Negative
Samples for CWE-787, CWE-125, CWE-476, CWE-502, and CWE-094 (the five classes flagged
`requires_safety_boundary_negative: true`) — notably **not** CWE-416 or CWE-362, which have no
safety-toggle mechanism to over-flag in the first place (research.md #5/#6). This five-class set
being narrower than Rust's seven-class Unsafe-Boundary set is expected, not a gap.

## 6. Confirm reviewer discoverability (SC-002)

Pick any `corpus/zig/cwe-*/` directory at random. A reviewer should be able to name its
vulnerability class and find its gold entry in `gold.sarif.json` (by matching `uri`) in well under
2 minutes, using only the directory name and file listing.

## 7. Scanner integrator smoke test (SC-005)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/zig/gold.sarif.json \
  --scanner /path/to/real_scanner_output.sarif.json
```

**Expected outcome**: The command runs to completion and prints a precision/recall/F1 report
without any corpus-specific flags or code changes.
