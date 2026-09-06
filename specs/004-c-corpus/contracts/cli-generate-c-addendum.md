# Contract Addendum: `tools/generate_gold.py` CLI (C)

**Feature**: `specs/004-c-corpus/spec.md`

Extends `specs/001-java-go-python-corpus/contracts/cli-generate.md`, already extended twice by
`specs/002-rust-corpus/contracts/cli-generate-rust-addendum.md` and
`specs/003-zig-corpus/contracts/cli-generate-zig-addendum.md` — read all three first. Everything
there is unchanged except the one item below. No other contract (`cli-evaluate.md`,
`marker-format.md`, `corpus-layout.md`) requires any change for C — see research.md §3.

## `--language` choices extended again

```text
python tools/generate_gold.py --language {java|go|python|rust|zig|c}
```

`c` walks `corpus/c/` and writes `corpus/c/gold.sarif.json`, using the exact same marker-parsing,
variant-count, and SARIF-structural-validation rules already specified in `marker-format.md` — no
new parsing logic, since C99+'s `//` line-comment syntax is already covered by that contract's
"native comment syntax" wording.

## Everything else: unchanged

- Output shape (stdout JSON summary), exit codes, and determinism guarantee are identical to the
  existing contract, with `"language": "c"` in the summary object.
- `contracts/corpus-layout.md`'s directory pattern already generalizes to
  `corpus/c/cwe-<id>-<slug>/{vuln_variant_N,negative_N}.c` with no wording change needed. The
  single-character language directory name (`c`) is accommodated without change: the contract keys
  off `corpus/<language>/`, and `CLASS_DIR_RE` matches only the class subdirectories beneath it.
- `contracts/marker-format.md`'s marker token, one-marker-per-vulnerable-sample rule, and
  no-marker-on-negative-samples rule apply unchanged to C samples, including Dangerous-Function
  Negative Samples (`data-model.md`'s `Sample.negative_subtype = dangerous_function`) — those remain
  ordinary `kind = negative` samples to the generator; the soundness of their flagged library call
  is corpus-review guidance, not a generator-enforced rule (research.md §2).
