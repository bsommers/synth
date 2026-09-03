# Contract: In-Source Gold Marker Format

**Consumers**: corpus sample authors (write markers), `tools/generate_gold.py` (parses them).

## Format

A vulnerable sample marks its sink with a single-line comment, in the language's native comment
syntax, placed on the line immediately above the vulnerable statement:

```java
// GOLD: CWE-089
String query = "SELECT * FROM users WHERE id = " + userId;
```

```go
// GOLD: CWE-078
out, _ := exec.Command("sh", "-c", userInput).CombinedOutput()
```

```python
# GOLD: CWE-502
obj = pickle.loads(untrusted_bytes)
```

- Exact token: `GOLD: CWE-<3-digit-id>` (case-sensitive, single space after the colon). The
  generator rejects any other spacing/casing rather than guessing.
- Exactly one marker per vulnerable sample. A sample with zero or more than one marker fails
  generation with a clear error naming the file.
- The finding's `start_line` in the emitted `gold.sarif.json` is the line **below** the marker
  (the sink itself), not the marker's own line.
- Negative samples MUST NOT contain a `GOLD:` marker anywhere in the file.

## Generator behavior (`tools/generate_gold.py`)

CLI invocation, arguments, and exit codes are specified in
[cli-generate.md](./cli-generate.md); this section covers marker→SARIF semantics.

- **Input**: `corpus/<language>/` directory tree.
- **Output**: `corpus/<language>/gold.sarif.json`, a SARIF v2.1.0 document whose `runs[0].results`
  contains one entry per marker found, sorted by `(uri, start_line, rule_id)` for determinism
  (constitution Principle II).
- **Before writing**, the generator validates its own output against the SARIF v2.1.0 structural
  check defined in research.md #7 (required `$schema`/`version`/`runs`/`tool.driver.name` fields,
  and required per-result fields). A structurally invalid document is never written — this is a
  generator bug, not a corpus-authoring error, and fails loudly rather than emitting bad output.
- **Errors** (non-zero exit, message to stderr, per constitution Principle III):
  - A `cwe-<id>-*` directory contains a vulnerable sample whose marker's CWE id doesn't match the
    directory's `<id>`.
  - A vulnerable sample has zero or multiple markers.
  - A negative sample contains a marker.
  - `variant_index` values for a class+language+kind aren't contiguous from 1, or the count
    doesn't match that class's required count (2, or 3 if `TAXONOMY.md` flags
    `needs_3rd_variant: yes` — see data-model.md `VulnerabilityClass.needs_3rd_variant`).
  - The generated document fails the SARIF v2.1.0 structural check above (should not happen in
    practice; indicates a generator defect).

## Compatibility

Re-running the generator on an unchanged `corpus/<language>/` tree MUST produce a byte-identical
`gold.sarif.json` (Principle II) — this is what the self-consistency contract test in
`tests/contract/test_corpus_self_consistency.py` relies on.
