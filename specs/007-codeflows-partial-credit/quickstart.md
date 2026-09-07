# Quickstart: Validating CodeFlows Partial-Credit Scoring & ATT&CK/ATLAS Mapping

A runnable validation guide. Definitions live in [data-model.md](./data-model.md); CLI contracts
live in [contracts/cli-score-codeflows.md](./contracts/cli-score-codeflows.md) and
[contracts/cli-technique-mapping.md](./contracts/cli-technique-mapping.md).

## Prerequisites

- Python 3.11+ on `PATH`. No other toolchain.
- All six language corpora complete with depth coverage (`005`, `006` already landed).

## 1. Baseline comparator is provably untouched (Principle V gate)

```bash
python -m pytest tests/contract/test_evaluate_scanner_unchanged.py -q
git diff --stat -- tools/evaluate_scanner.py
```

**Expected**: test passes; the `git diff --stat` line prints nothing at all for
`tools/evaluate_scanner.py` — zero lines changed by this feature.

## 2. Gold regeneration is additive only

```bash
for lang in java go python rust zig c; do
  python tools/generate_gold.py --language "$lang" > /dev/null
done
python -m pytest tests/contract/test_gold_files_unchanged.py -q
```

**Expected**: the pinned hashes were updated deliberately, once, for all six languages, in this
feature's own change (research.md #7) — so this passes against the *new* pinned values, and a
`git log -p` on the hash-pin test shows exactly one comment explaining the move for each language.

## 3. Self-consistency: gold-vs-gold reports full flow fidelity

```bash
for lang in java go python rust zig c; do
  echo -n "$lang: "
  python tools/score_codeflows.py --gold "corpus/$lang/gold.sarif.json" \
                                   --scanner "corpus/$lang/gold.sarif.json" \
    | python -c "import json,sys; d=json.load(sys.stdin)['flow_fidelity']['overall']; print(d)"
done
```

**Expected**: for every language, `flow_wrong_source == 0` and `no_flow_reported == 0` —
the gold file matched against itself must trivially report every depth-eligible finding as
`flow_matched`, since its own `codeFlows` is exactly the flow being checked against.

## 4. A sink-flagger scores zero flow fidelity without losing recall

```bash
python - <<'EOF'
import json, subprocess
gold = json.load(open("corpus/python/gold.sarif.json"))
sink_flagger = {**gold, "runs": [{**gold["runs"][0],
    "results": [{k: v for k, v in r.items() if k != "codeFlows"} for r in gold["runs"][0]["results"]]}]}
json.dump(sink_flagger, open("/tmp/sink_flagger.sarif.json", "w"))
EOF
python tools/evaluate_scanner.py --gold corpus/python/gold.sarif.json --scanner /tmp/sink_flagger.sarif.json \
  | python -c "import json,sys; print(json.load(sys.stdin)['metrics'])"
python tools/score_codeflows.py --gold corpus/python/gold.sarif.json --scanner /tmp/sink_flagger.sarif.json \
  | python -c "import json,sys; print(json.load(sys.stdin)['flow_fidelity']['overall'])"
```

**Expected**: `evaluate_scanner.py` reports `Recall: 1.0` (every sink was flagged) while
`score_codeflows.py` reports `flow_matched: 0` and `no_flow_reported` equal to every depth-eligible
finding — this is the exact discrimination this feature exists to add (spec User Story 1).

## 5. Technique mapping completeness (SC-002)

```bash
python tools/technique_mapping.py --validate
```

**Expected**: exit code `0`, `{"classes_checked": <n>, "unmapped": [], "malformed_ids": []}` — every
CWE class in `corpus/TAXONOMY.md` has a valid entry in `corpus/TECHNIQUE_MAPPING.md`.

## 6. Aggregate a scan by technique

```bash
python tools/score_codeflows.py --gold corpus/go/gold.sarif.json \
                                 --scanner /path/to/gosec_output.sarif.json \
  | python -c "import json,sys; print(json.load(sys.stdin)['by_technique'])"
```

Read this alongside `tools/recall_by_shape.py`'s per-class breakdown — `by_technique` answers "how
does this scanner do against MITRE-indexed technique categories," a different rollup of the same
underlying findings, not a replacement for the existing per-class view.
