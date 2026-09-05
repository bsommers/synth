# Contract Addendum: `tools/generate_gold.py` CLI (Zig)

**Feature**: `specs/003-zig-corpus/spec.md`

Extends `specs/001-java-go-python-corpus/contracts/cli-generate.md`, already once extended by
`specs/002-rust-corpus/contracts/cli-generate-rust-addendum.md` — read both first. Everything
there is unchanged except the one item below. No other contract (`cli-evaluate.md`,
`marker-format.md`, `corpus-layout.md`) requires any change for Zig — see research.md #2.

## `--language` choices extended again

```text
python tools/generate_gold.py --language {java|go|python|rust|zig}
```

`zig` walks `corpus/zig/` and writes `corpus/zig/gold.sarif.json`, using the exact same
marker-parsing, variant-count, and SARIF-structural-validation rules already specified in
`marker-format.md` — no new parsing logic, since Zig's `//` line-comment syntax is already
covered by that contract's "native comment syntax" wording.

## Everything else: unchanged

- Output shape (stdout JSON summary), exit codes, and determinism guarantee are identical to the
  existing contract, with `"language": "zig"` in the summary object.
- `contracts/corpus-layout.md`'s directory pattern already generalizes to `corpus/zig/cwe-<id>-
  <slug>/{vuln_variant_N,negative_N}.zig` with no wording change needed.
- `contracts/marker-format.md`'s marker token, one-marker-per-vulnerable-sample rule, and
  no-marker-on-negative-samples rule apply unchanged to Zig samples, including Safety-Boundary
  Negative Samples (`data-model.md`'s `Sample.negative_subtype = safety_boundary`) — those remain
  ordinary `kind = negative` samples to the generator; their safety-toggle soundness is
  corpus-review guidance, not a generator-enforced rule (research.md #5).
