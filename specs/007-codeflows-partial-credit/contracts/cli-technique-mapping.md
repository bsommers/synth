# Contract: `tools/technique_mapping.py` CLI

**Consumers**: benchmark maintainers validating the corpus's ATT&CK/ATLAS coverage;
`tools/score_codeflows.py` (imports the loader function, not the CLI); CI, as a standalone
completeness gate independent of any scanner run.

## Invocation

```text
python tools/technique_mapping.py --validate [--taxonomy <path>] [--mapping <path>]
```

| Argument | Required | Default | Meaning |
|---|---|---|---|
| `--validate` | yes (only supported mode) | — | Checks every CWE class in `--taxonomy` has a row in `--mapping`, per data-model.md's Technique Mapping validation rules. |
| `--taxonomy` | no | `corpus/TAXONOMY.md` | Path to the taxonomy table. |
| `--mapping` | no | `corpus/TECHNIQUE_MAPPING.md` | Path to the technique mapping table. |

## Output (stdout, JSON)

```json
{
  "classes_checked": 0,
  "unmapped": [],
  "malformed_ids": []
}
```

- `unmapped`: CWE IDs present in the taxonomy with no corresponding row, or a row with both ID
  lists empty and no `none` marker in `note`.
- `malformed_ids`: `{cwe_id, framework, value}` entries for any technique ID that fails the
  `T####[.###]` (ATT&CK) or `AML.T####` (ATLAS) syntax check.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Every taxonomy class has a valid mapping entry (`unmapped` and `malformed_ids` both empty). |
| `1` | One or more classes unmapped or malformed, or either input file is missing/unparseable. |

## Library interface (used by `score_codeflows.py`, not just the CLI)

```text
load_technique_mapping(mapping_path) -> dict[cwe_id -> {"attck": [...], "atlas": [...], "note": str}]
```

Pure function, no I/O side effects beyond reading `mapping_path`; deterministic given the same
file content (Principle II). `score_codeflows.py` imports this function directly rather than
shelling out to this script.
