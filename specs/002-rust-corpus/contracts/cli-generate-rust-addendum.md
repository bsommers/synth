# Contract Addendum: `tools/generate_gold.py` CLI (Rust)

**Feature**: `specs/002-rust-corpus/spec.md`

Extends `specs/001-java-go-python-corpus/contracts/cli-generate.md` — read that document first.
Everything there is unchanged except the one item below. No other contract in `001`
(`cli-evaluate.md`, `marker-format.md`, `corpus-layout.md`) requires any change for Rust — see
research.md #2/#3.

## `--language` choices extended

```text
python tools/generate_gold.py --language {java|go|python|rust}
```

`rust` walks `corpus/rust/` and writes `corpus/rust/gold.sarif.json`, using the exact same
marker-parsing, variant-count, and SARIF-structural-validation rules already specified in
`marker-format.md` — no new parsing logic, since Rust's `//` line-comment syntax is already
covered by that contract's "native comment syntax" wording and the generator's marker regex is
plain-text, not language-aware.

## Everything else: unchanged

- Output shape (stdout JSON summary), exit codes, and determinism guarantee are identical to the
  existing contract, with `"language": "rust"` in the summary object.
- `contracts/corpus-layout.md`'s directory pattern already generalizes to `corpus/rust/cwe-<id>-
  <slug>/{vuln_variant_N,negative_N}.rs` with no wording change needed (it already describes the
  pattern as `(language, cwe_id)`-scoped, not hardcoded to three languages).
- `contracts/marker-format.md`'s marker token, one-marker-per-vulnerable-sample rule, and
  no-marker-on-negative-samples rule apply unchanged to Rust samples, including Unsafe-Boundary
  Negative Samples (`data-model.md`'s `Sample.negative_subtype`) — those remain ordinary
  `kind = negative` samples to the generator; their `unsafe`-soundness is corpus-review guidance,
  not a generator-enforced rule (research.md #5).
