# Contract Addendum: `tools/generate_gold.py` CLI (C++)

**Feature**: `specs/008-cpp-corpus/spec.md`

Extends `specs/001-java-go-python-corpus/contracts/cli-generate.md` and subsequent addenda.

## `--language` choices extended to include `cpp`

```text
python tools/generate_gold.py --language {java|go|python|rust|zig|c|cpp}
```

When `--language cpp` is specified:
1. Walks `corpus/cpp/`.
2. Identifies all class directories matching `cwe-(\d{3})-`.
3. Discovers `.cpp` and `.hpp` / `.h` files across single-function variants, interprocedural depth files, and cross-file sample subdirectories.
4. Validates gold and source markers according to existing contract rules.
5. Emits `corpus/cpp/gold.sarif.json` formatted as valid SARIF v2.1.0 including `codeFlows` on depth findings.
6. Prints JSON summary to stdout: `{"language": "cpp", "gold_path": "corpus/cpp/gold.sarif.json", "classes_found": 23, "findings_written": 65}`.

## Invariant Guarantees
- Exit code 0 on success; non-zero exit code with error message to stderr on validation failure.
- Deterministic output matching SARIF v2.1.0 specification.
- Evaluator `tools/evaluate_scanner.py` remains bit-for-bit unchanged.
