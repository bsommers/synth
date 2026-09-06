# Quickstart: Validating Inter-procedural and Cross-File Corpus Depth

A runnable validation guide, not an implementation walkthrough — it proves the completed feature
satisfies its success criteria. Field definitions live in [data-model.md](./data-model.md); layout
and marker rules live in
[contracts/corpus-layout-depth-addendum.md](./contracts/corpus-layout-depth-addendum.md).

## Prerequisites

- Python 3.11 on `PATH`.
- All six language corpora at full coverage (`corpus/STATUS.md`).
- The Python corpus extended with depth samples (this feature).

## 1. Regression gate: every pre-existing corpus is untouched (SC-006)

```bash
for lang in java go python rust zig c; do
  python tools/generate_gold.py --language "$lang" > /dev/null
done
git diff --stat -- 'corpus/*/gold.sarif.json'
```

**Expected outcome**: empty output for java, go, rust, zig, and c — byte-identical gold files.
(`corpus/python/gold.sarif.json` legitimately grows once this feature's samples are authored.)

This check is now a cheap net rather than a load-bearing safety mechanism. The five non-pilot corpora
are untouched **by construction**: this feature changes no existing rule, adds no column those
languages use, and collects depth samples as a separate category, so nothing in their generation path
moves. An earlier draft relaxed the variant-count contract for all six languages at once, which is
what made this step critical; that change was dropped (research.md §3).

## 2. Regenerate and confirm determinism

```bash
python tools/generate_gold.py --language python
python tools/generate_gold.py --language python
git diff --exit-code corpus/python/gold.sarif.json
```

**Expected outcome**: the file is byte-identical across two consecutive runs.

## 3. Self-consistency including depth samples (SC-001)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner corpus/python/gold.sarif.json
```

**Expected outcome**: `Precision` and `Recall` both `1.0`, zero false positives and negatives,
`True_Positives` equal to the corpus's total marker count (50 projected: 37 existing + 9
inter-procedural + 4 cross-file).

## 4. Each cross-file group yields exactly one finding, at the sink

```bash
python - <<'EOF'
import json, pathlib
gold = json.load(open("corpus/python/gold.sarif.json"))
uris = [r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        for r in gold["runs"][0]["results"]]
for group in sorted(pathlib.Path("corpus/python").glob("cwe-*/vuln_crossfile_*")):
    hits = [u for u in uris if u.startswith(str(group) + "/")]
    print(f"{group}: {len(hits)} finding(s) -> {hits}")
    assert len(hits) == 1, "a cross-file group must yield exactly one finding"
EOF
```

**Expected outcome**: one finding per group, and its path is the sink file — never the file holding
the untrusted source.

## 5. Recall broken down by depth shape (SC-003)

```bash
python tools/recall_by_shape.py \
  --gold corpus/python/gold.sarif.json \
  --scanner tests/fixtures/python_single_function_scanner.sarif.json
```

**Expected outcome**: recall near 1.0 for `single_function`, and **0.0** for both `interprocedural`
and `cross_file`.

Then the measurement that actually matters — against a real scanner already benchmarked in
[`docs/SCANNER_COMPARISON.md`](../../docs/SCANNER_COMPARISON.md):

```bash
# using a real Semgrep or Bandit run over corpus/python/
python tools/recall_by_shape.py \
  --gold corpus/python/gold.sarif.json \
  --scanner /path/to/semgrep_python.sarif.json
```

**Expected outcome**: for the four classes carrying all three shapes (CWE-089/078/079/022), recall on
the depth shapes is measurably below recall on `single_function` samples **of those same classes**.

Read the per-class breakdown, not the totals. Aggregate recall would be confounded: Semgrep already
scores 0.081 and Bandit 0.189 on the existing Python corpus, so both miss most findings for reasons
unrelated to depth. Holding the scanner and the class set fixed and varying only the shape is what
makes the difference attributable to analysis depth.

## 6. A single-file scanner misses every cross-file sample (SC-004)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner tests/fixtures/python_single_file_scanner.sarif.json
```

**Expected outcome**: `False_Negatives` equal to the number of cross-file samples (4 projected), and
those specific samples are the ones missed — confirming cross-file capability is measured, not
assumed.

## 7. A flow-flagging scanner takes false positives on sanitized paths (SC-005)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner tests/fixtures/python_flow_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0`, attributable *only* to the Path-Sanitized Negative
Samples.

This is the step that keeps the sink-only gold design honest. Because a depth sample's ground truth
is a single location at the sink (research.md §1), a scanner could otherwise score perfectly by
flagging every sink without following any flow. These negatives penalize exactly that: the flow is
present and does reach the sink, but a sanitizer on the path makes it safe.

## 7a. Publish what this design cannot distinguish (SC-009)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/python/gold.sarif.json \
  --scanner tests/fixtures/python_sink_only_scanner.sarif.json
python tools/recall_by_shape.py \
  --gold corpus/python/gold.sarif.json \
  --scanner tests/fixtures/python_sink_only_scanner.sarif.json
```

**Expected outcome**: `Recall` of **1.0 on every shape**, including `cross_file`, together with
`False_Positives` equal to the number of Path-Sanitized Negatives — so `Precision < 1.0`.

That result is the honest limit of the sink-only gold design (research.md §1), and it belongs in
`docs/SCANNER_COMPARISON.md` as a measured row rather than a caveat in prose: **this corpus separates
real flow analysis from sink-flagging by precision, not by recall.** A scanner that follows nothing
still finds every sink, because every gold finding sits at a sink. Only the false positives on
sanitized paths distinguish it — which is exactly what the deferred `codeFlows` partial-credit work
would change, by crediting a scanner for reconstructing the path rather than only for landing on its
endpoint.

## 8. Shape is readable from the listing (SC-002)

```bash
ls corpus/python/cwe-089-sql-injection/
```

**Expected outcome**: a reviewer can tell each sample's depth shape from its name alone —
`vuln_variant_*` (single function), `vuln_interproc_*` (one file, multiple functions),
`vuln_crossfile_*/` (a directory spanning files) — in well under a minute, without opening
`TAXONOMY.md`.

## 9. Flow-bearing coverage is complete and reasoned (SC-007)

```bash
grep -E "is_flow_bearing" corpus/TAXONOMY.md | head -5
```

**Expected outcome**: every class row carries an `is_flow_bearing` value, and every `false` row
records why the class has no source-to-sink path (a missing check, a hardcoded constant, or an
ordering error). No class is left silently unaddressed.

## 10. Corpus stayed readable (SC-008)

```bash
find corpus/python -name '*.py' | wc -l
```

**Expected outcome**: 80 files (up from 54, +48%) — inside SC-008's "no more than roughly half again"
guard rail. If this number is much larger, the feature drifted toward volume and away from
discrimination per sample, which would contradict its own premise.
