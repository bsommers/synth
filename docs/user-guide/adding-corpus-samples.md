# Adding Corpus Samples

How to add or change vulnerable and negative samples and keep the ground truth correct. The reference
is [`../CORPUS.md`](../CORPUS.md); this page is the task-oriented checklist.

## The one rule: gold is generated

Never hand-edit `corpus/<language>/gold.sarif.json`. It is derived deterministically from in-source markers by
`tools/generate_gold.py`. If gold looks wrong, fix the marker and regenerate.

## Marker conventions

| Marker | Where | Used by |
|---|---|---|
| `GOLD: CWE-NNN` in a line comment (`#`, `//`, `/* */`) or a JSON string value | the line immediately above the vulnerable sink | every vulnerable sample (exactly one per sample) |
| `SOURCE: CWE-NNN` | the line immediately above the untrusted input | depth samples only (`vuln_interproc_*`, `vuln_crossfile_*`); also matches `GOLD_SOURCE:` |
| none | negative samples | must contain neither marker |

Format is case-sensitive: `GOLD: CWE-` plus exactly three digits (`CWE-089`, not `CWE-89`).
Single-function samples must not carry a `SOURCE` marker. A cross-file group
(`vuln_crossfile_N/`) is one logical sample: exactly one `GOLD` and one `SOURCE` across all its files.

Example (`corpus/python/cwe-089-sql-injection/vuln_interproc_1.py`):

```python
def handle_profile_request(conn, request):
    # SOURCE: CWE-089
    user_id = request["query"]["id"]
    return _lookup(conn, user_id)

def _run_query(conn, query):
    cursor = conn.cursor()
    # GOLD: CWE-089
    cursor.execute(query)
```

## Naming and layout

```text
corpus/<language>/cwe-<3-digit>-<slug>/
    vuln_variant_1.<ext>  vuln_variant_2.<ext>  [vuln_variant_3.<ext>]
    negative_1.<ext>      [negative_2.<ext> ...]
    vuln_interproc_1.<ext>   vuln_crossfile_1/{handler,database}.<ext>   negative_interproc_1.<ext>
```

Numbering must be contiguous from 1. A third variant is required only for classes flagged
`needs_3rd_variant` in [`corpus/TAXONOMY.md`](../../corpus/TAXONOMY.md); depth samples exist only for
classes flagged `is_flow_bearing`.

## Add a sample to an existing class

1. Create the file next to its siblings with the next number.
2. For a vulnerable sample, add the `GOLD:` marker (and `SOURCE:` for depth shapes) above the sink.
3. For depth samples, keep the sink line free of string concatenation or composition. Build the
   value in the caller so the sink receives an opaque parameter (the depth-sink discipline test enforces this).
4. Use only placeholder secrets (for example `hunter2_placeholder_password`) and RFC 2606 domains
   such as `example.com`. No real keys, credentials or live targets.
5. Regenerate and self-check:

```bash
python3 tools/generate_gold.py --language <language>
python3 tools/evaluate_scanner.py \
  --gold corpus/<language>/gold.sarif.json --scanner corpus/<language>/gold.sarif.json
```

   The self-check must report `Precision` and `Recall` of `1.0`. The generator error names the file
   and rule when a marker is wrong.

6. Update the gold pin. `tests/contract/test_gold_files_unchanged.py` stores a SHA-256 of each
   generated gold file in `EXPECTED_SHA256`, so any intended change to gold makes it fail until you update
   the hash for that language. Review the diff of `gold.sarif.json` first, then copy the new hash:

```bash
sha256sum corpus/<language>/gold.sarif.json
```

7. Run the whole suite: `python3 -m pytest tests/ -q`.

## Add a new vulnerability class

1. Add a row to `corpus/TAXONOMY.md` (CWE, slug, per-language support, `needs_3rd_variant`, `is_flow_bearing`, notes).
2. Create `corpus/<language>/cwe-<id>-<slug>/` with 2 vulnerable variants (3 if flagged), at least 1 negative.
3. Regenerate gold, self-check, update the hash pin, run tests, as above.

## Language-specific discipline suites

Several languages have false-positive discipline tests that require specific negative samples
(for example Rust unsafe-boundary, Zig safety-boundary, C dangerous-function, C++ RAII, JavaScript
prototype, Python path-sanitized, C# safe API, TypeScript type-guard, PHP defenses, Solidity
ReentrancyGuard/SafeERC20). They live in `tests/contract/test_*_discipline.py`. If pytest fails after your change,
read the failing test's docstring to see which negative sample it expects.

## Companion suites and new languages

- Companion suites (`crypto-jwt-ssrf`, `concurrency-toctou`, `xxe-deserialization`, `sanitizer-bypass`, ...) follow the same
  marker rules and use `--language <suite-name>` with the generator. See their suite docs for per-suite
  structure ([crypto-jwt-ssrf](../CRYPTO_JWT_SSRF_SUITE.md),
  [concurrency-toctou](../CONCURRENCY_TOCTOU_SUITE.md), [xxe-deserialization](../XXE_DESERIALIZATION_SUITE.md),
  [sanitizer-bypass](../SANITIZER_BYPASS_SUITE.md)).
- **Per-suite variant override**: by default each class needs 2 vulnerable variants (3 when listed in the taxonomy's
  `needs_3rd_variant`). A suite can override this in `SUITE_VARIANT_COUNTS` in `tools/generate_gold.py`;
  `sanitizer-bypass` is set to 4 (`vuln_variant_1..4`, one per language) and also needs 4 negatives
  (`negative_1..4`). Also list the suite in the early-return tuple of `_load_needs_3rd_variant` so the taxonomy's 3rd-variant rules are skipped.
- The `--language` argument of `generate_gold.py` is a fixed list; run it with `--help` to see
  it. A brand-new language is a larger feature (rollout rule in the project constitution), not a casual
  addition.

## Keep docs coherent

When counts or coverage change, refresh `README.md`, `docs/*`, `corpus/STATUS.md`, `CLAUDE.md`,
`CHANGELOG.md` and `docs/QUICKSTART_CHEATSHEET.md` so totals (samples, gold findings, test count) and
cross-references stay accurate.
