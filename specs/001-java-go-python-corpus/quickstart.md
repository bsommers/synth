# Quickstart: Validating the Synthetic Vulnerability Corpus

This is a runnable validation guide, not an implementation walkthrough — it proves a completed
language corpus satisfies the spec's own success criteria (SC-001, SC-005, SC-006). Full field
definitions live in [data-model.md](./data-model.md); CLI details live in
[contracts/cli-evaluate.md](./contracts/cli-evaluate.md).

## Prerequisites

- Python 3.11 on `PATH` (for `tools/generate_gold.py` and `tools/evaluate_scanner.py`).
- Repository checked out with a completed `corpus/<language>/` tree for the language you're
  validating (see [contracts/corpus-layout.md](./contracts/corpus-layout.md)).

## 1. Regenerate gold findings from source markers

```bash
python tools/generate_gold.py --language python
```

**Expected outcome**: `corpus/python/gold.sarif.json` is (re)written. Running this command twice
in a row with no source changes MUST produce a byte-identical file (Principle II) — diff it to
confirm:

```bash
git diff --exit-code corpus/python/gold.sarif.json
```

## 2. Run the self-consistency check (SC-001)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner corpus/python/gold.sarif.json
```

**Expected outcome**: `Precision` and `Recall` both `1.0`, `False_Positives` and
`False_Negatives` both `0`, and `True_Positives` equal to the corpus's total marker count.

Repeat for `java` and `go` once each language's corpus is complete, per the constitution's
rollout order — do not expect Go or Python results before Java's corpus reaches this same clean
result first.

## 3. Confirm negative samples are exercised (SC-006)

Point the harness at a scanner output that (incorrectly) flags every sample, including negatives,
to confirm the harness actually counts a false positive when one is fed to it:

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner tests/fixtures/python_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0` — proving negative samples aren't inert files that
the harness silently ignores.

## 4. Confirm reviewer discoverability (SC-002)

Pick any `corpus/<language>/cwe-*/` directory at random. A reviewer should be able to name its
vulnerability class and find its gold entry in `gold.sarif.json` (by matching `uri`) in well
under 2 minutes, using only the directory name and file listing — no other documentation.

## 5. Scanner integrator smoke test (SC-005)

Run any real, installed SAST scanner that supports the language against `corpus/<language>/`,
producing its own SARIF output, then:

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner /path/to/real_scanner_output.sarif.json
```

**Expected outcome**: The command runs to completion and prints a precision/recall/F1 report
without any corpus-specific flags or code changes — confirming the corpus is consumable by an
arbitrary scanner, not just the harness's own self-check.
