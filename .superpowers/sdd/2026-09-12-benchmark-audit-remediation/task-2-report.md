# Task 2 Report: Relative URI Shape Misattribution and Alias Matching (#53, #62)

## Status
DONE

## Commit
`6ab665b10153079b5ee7e7f9dbda94dc90fbbd55`

## Changes
- **`tools/recall_by_shape.py`**:
  - Imported `rules_match` from `tools.technique_mapping`.
  - Added `allow_aliases: bool = False` to `recall_by_shape`.
  - Integrated `rules_match(g.rule_id, s.rule_id, allow_aliases=allow_aliases)` into candidate match collection.
  - Inherited shape category and rule ID for matched scanner findings from the corresponding gold findings so that relative scanner URIs (e.g. `main.c`) do not fall back to `single_function` when matching `cross_file` gold findings.
  - Ensured `_finalize` computes non-negative `fp = max(0, alerts - matched)`.
  - Added `--allow-aliases` flag to CLI argument parser.
- **`tests/unit/test_recall_by_shape.py`**:
  - Added regression test `test_recall_by_shape_relative_uri_no_negative_fp` verifying relative URI matching in cross-file shapes produces `alerts == 1`, `matched == 1`, and `fp == 0`.
  - Added `test_recall_by_shape_allow_aliases` verifying alias matching across related CWEs.
  - Added `test_recall_by_shape_cli_allow_aliases` verifying CLI argument handling for `--allow-aliases`.

## Test Results
```
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 12 items

tests/unit/test_recall_by_shape.py ............                          [100%]

============================== 12 passed in 0.03s ==============================
```
Full suite: 470 passed in 4.08s.
