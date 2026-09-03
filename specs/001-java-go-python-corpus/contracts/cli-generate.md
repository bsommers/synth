# Contract: `tools/generate_gold.py` CLI

**Consumers**: corpus authors and CI, per each language's rollout checkpoint task
(T030/T053/T073); referenced by quickstart.md step 1.

Added per `/speckit-analyze` finding D2: constitution Principle III requires every CLI capability
to have "explicit, documented arguments," and this generator previously had no contract of its
own (only `evaluate_scanner.py` did, in [cli-evaluate.md](./cli-evaluate.md)).

## Invocation

```text
python tools/generate_gold.py --language {java|go|python}
```

| Argument | Required | Default | Meaning |
|---|---|---|---|
| `--language` | yes | — | Which `corpus/<language>/` tree to scan and regenerate the gold file for. Exactly one language per invocation — there is no "all languages" mode, so a caller can regenerate one language without touching another's already-published `gold.sarif.json`. |

## Behavior

Walks `corpus/<language>/`, extracts `GOLD:` markers per
[marker-format.md](./marker-format.md), validates the marker/variant/schema rules there, and
writes `corpus/<language>/gold.sarif.json`. See marker-format.md for the full validation and
error list — this file only specifies the CLI surface.

## Output (stdout, JSON)

On success, prints a short summary to stdout (not the full SARIF document, which is written to
disk):

```json
{
  "language": "java",
  "gold_path": "corpus/java/gold.sarif.json",
  "classes_found": 20,
  "findings_written": 40
}
```

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Gold file written successfully. |
| `1` | `corpus/<language>/` does not exist, or any marker/variant/schema validation rule from `marker-format.md` was violated — the specific violation is printed to stderr, and no file is written (never leave a partially-written or invalid `gold.sarif.json` on disk). |

## Determinism (Principle II)

Running this command twice in a row against an unchanged `corpus/<language>/` tree MUST produce a
byte-identical `gold.sarif.json` — no timestamps, no unordered iteration. This is what
`tests/unit/test_generate_gold.py` and `tests/contract/test_corpus_self_consistency.py` assert.
