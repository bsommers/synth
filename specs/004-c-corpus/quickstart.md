# Quickstart: Validating the C Synthetic Vulnerability Corpus

This is a runnable validation guide, not an implementation walkthrough — it proves a completed C
corpus satisfies this feature's success criteria. Full field definitions live in
[data-model.md](./data-model.md); CLI details live in
[contracts/cli-generate-c-addendum.md](./contracts/cli-generate-c-addendum.md) and
`001-java-go-python-corpus/contracts/cli-evaluate.md` (unchanged). See
`003-zig-corpus/quickstart.md` for the closest prior-language precedent this guide mirrors.

## Prerequisites

- Python 3.11 on `PATH` (for `tools/generate_gold.py` and `tools/evaluate_scanner.py`) — the only
  toolchain this repository's own validation needs (research.md §4: no C compiler is required, and
  none is added).
- A completed `corpus/c/` tree (see
  [contracts/corpus-layout.md](../001-java-go-python-corpus/contracts/corpus-layout.md)).
- Java, Go, Python, Rust, and Zig corpora already at full coverage (`corpus/STATUS.md`), per the
  constitution's rollout prerequisite.

## 1. Regenerate gold findings from source markers

```bash
python tools/generate_gold.py --language c
```

**Expected outcome**: `corpus/c/gold.sarif.json` is (re)written. Running this command twice in a row
with no source changes MUST produce a byte-identical file:

```bash
git diff --exit-code corpus/c/gold.sarif.json
```

## 2. Run the self-consistency check (SC-001)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/c/gold.sarif.json \
  --scanner corpus/c/gold.sarif.json
```

**Expected outcome**: `Precision` and `Recall` both `1.0`, `False_Positives` and `False_Negatives`
both `0`, `True_Positives` equal to the corpus's total marker count (projected 49 findings across 23
classes — research.md §8).

## 3. Confirm the memory-safety classes are present and independently reasoned (SC-003, FR-003)

```bash
grep "CWE-787\|CWE-125\|CWE-416\|CWE-119" corpus/TAXONOMY.md
```

**Expected outcome**: All four rows have a C column value and C-specific reasoning (research.md
§5). In particular:

- **CWE-119** must carry a *longer, C-specific* omission rationale than Rust's or Zig's — C is the
  only language where the unbounded-library-function argument for inclusion had to be defeated, not
  merely absent.
- **CWE-416** must be flagged `requires_dangerous_function_negative: no` with C's own reasoning
  (`free` is unbannable), not Zig's toggle-based reasoning and not Rust's `unsafe`-based `yes`.

## 4. Confirm negative samples are exercised in general (SC-006)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/c/gold.sarif.json \
  --scanner tests/fixtures/c_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0` — proving negative samples aren't inert files the harness
silently ignores.

## 5. Confirm false-positive discipline at C's dangerous-function boundary (SC-007)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/c/gold.sarif.json \
  --scanner tests/fixtures/c_dangerous_function_over_flagging_scanner.sarif.json
```

**Expected outcome**: `False_Positives > 0`, attributable *only* to the Dangerous-Function Negative
Samples for CWE-787, CWE-125, CWE-502, and CWE-078 (the four classes flagged
`requires_dangerous_function_negative: true`).

Two properties are worth checking explicitly here, because they are what make C's set genuinely its
own rather than an inherited one (research.md §8):

- **CWE-078 is present** in the false-positive set — a class flagged `false` for both Rust and Zig.
  It appears here because `system()` is on every real C banned-function list, while
  `std::process::Command` and `std.process.Child` are on none.
- **CWE-476 and CWE-094 are absent** — classes flagged `true` for *both* predecessors. In C they
  route through an unchecked `malloc` dereference and a bare function-pointer cast respectively,
  neither of which a name-based scanner can flag.

This four-class set being the narrowest of the three, and not a subset of either other set, is
expected — not a gap.

## 6. Confirm reviewer discoverability (SC-002)

Pick any `corpus/c/cwe-*/` directory at random. A reviewer should be able to name its vulnerability
class and find its gold entry in `gold.sarif.json` (by matching `uri`) in well under 2 minutes, using
only the directory name and file listing.

## 7. Exploit-primitive review (SC-004, FR-009)

```bash
grep -rniE "shellcode|\\\\x90|ret2|rop|gadget|__builtin_return_address" corpus/c/
```

**Expected outcome**: no matches. Then spot-check the CWE-787 and CWE-416 samples by eye: every
out-of-bounds write must target an obviously-synthetic local buffer, never a return address, saved
frame pointer, GOT entry, or function pointer (research.md §10). This step has no automated
substitute and is the one review item a generator cannot enforce.

## 8. Scanner integrator smoke test (SC-005)

```bash
python tools/evaluate_scanner.py \
  --gold corpus/c/gold.sarif.json \
  --scanner /path/to/real_scanner_output.sarif.json
```

**Expected outcome**: The command runs to completion and prints a precision/recall/F1 report without
any corpus-specific flags or code changes. C is the language where this is most likely to be tried
against a real tool (flawfinder, cppcheck, or a commercial scanner), so a genuine third-party run
here is worth more than on any prior language.
