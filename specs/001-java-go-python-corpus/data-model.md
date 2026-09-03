# Phase 1 Data Model: Java, Go & Python Synthetic Vulnerability Corpus

Entities below correspond to the Key Entities in [spec.md](./spec.md). None require a database —
all are represented as files on disk plus records inside the generated `gold.sarif.json`; this
document defines their fields and relationships so the generator, harness, and future tasks agree
on shape.

## VulnerabilityClass

One CWE Top 25 entry, scoped to whether it applies to a given language.

| Field | Type | Notes |
|---|---|---|
| `cwe_id` | string | e.g. `"CWE-089"`. Zero-padded to 3 digits for stable directory sort order. |
| `slug` | string | Lowercase, hyphenated short name, e.g. `sql-injection`. Used in directory name. |
| `name` | string | Human-readable CWE title. |
| `applicable_languages` | set of `{java, go, python}` | Per research.md #1; a class absent from a language's set is intentionally omitted there (spec edge case), not a gap to fill later. |
| `omission_reason` | string, optional | Required when a language is excluded from `applicable_languages` — e.g. "no idiomatic unmanaged-memory equivalent in a memory-managed runtime." |
| `needs_3rd_variant` | boolean | Per research.md #4: defaults to `false` (2 variants — canonical + indirection — is the complete target); `true` only for classes where a syntactically-distinct 3rd variant was deliberately chosen to add robustness-testing value. |

## Sample

A single source file — either vulnerable or negative — belonging to one `VulnerabilityClass` and
one language.

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python` | |
| `cwe_id` | string | FK to `VulnerabilityClass`. |
| `kind` | `vulnerable \| negative` | Negative samples carry no gold finding. |
| `variant_index` | integer, 1-3 | Only meaningful for `kind = vulnerable`; see research.md #4 for what each index means. |
| `file_path` | string | `corpus/<language>/cwe-<id>-<slug>/<vuln_variant_N \| negative_N>.<ext>` |
| `marker_line` | integer, optional | The source line carrying the `GOLD: <cwe_id>` comment; present only for `kind = vulnerable`. Absence on a `vulnerable` sample is a generator error. |

**Validation rules** (enforced by `tools/generate_gold.py` and its tests, per constitution
Principle IV):

- Every `kind = vulnerable` sample MUST contain exactly one `GOLD: <cwe_id>` marker matching its
  own directory's `cwe_id` — a mismatched or missing marker fails generation for that language.
- Every `kind = negative` sample MUST contain zero `GOLD:` markers.
- `variant_index` values within one class+language+kind MUST be contiguous starting at 1 (no
  gaps), so a reviewer scanning a directory listing sees the full variant set at a glance.
- A class's vulnerable `variant_index` count MUST be exactly 2, unless `VulnerabilityClass.
  needs_3rd_variant` is `true` for that class, in which case it MUST be exactly 3 — this is what
  makes "full agreed coverage" (FR-009/SC-003) checkable per class rather than a judgment call.

## GoldFinding

One SARIF v2.1.0 `result` entry inside a language's `gold.sarif.json`, derived 1:1 from a
vulnerable `Sample`'s marker.

| Field | Type | Notes |
|---|---|---|
| `rule_id` | string | Equals the owning `VulnerabilityClass.cwe_id`. |
| `uri` | string | Repo-relative `file_path` of the source `Sample`. |
| `start_line` | integer | Equals the `Sample.marker_line` (or the line immediately below it, per the marker-format contract) at generation time. |

**Relationship**: `GoldFinding` is generated output, not hand-authored input — it exists only as
a function of a `Sample`'s marker. Regenerating from unchanged samples MUST produce byte-identical
output (constitution Principle II).

**Schema validity**: Before `gold.sarif.json` is written, its structure MUST pass the stdlib-only
SARIF v2.1.0 structural check defined in research.md #7 (required top-level fields, non-empty
`runs`, and required per-result fields) — this closes `/speckit-analyze` finding D1, which noted
no prior task actually verified generated output against the SARIF v2.1.0 shape the constitution
requires.

## LanguageCorpus

The aggregate unit the constitution's rollout rule (Java → Go → Python) tracks completion
against.

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python` | |
| `classes` | list of `VulnerabilityClass` | Only those with this language in `applicable_languages`. |
| `samples` | list of `Sample` | All samples for this language. |
| `gold_findings` | list of `GoldFinding` | This language's generated `gold.sarif.json` contents. |
| `is_complete` | boolean (derived) | True when every class in `classes` has its required variant count (2, or 3 if `needs_3rd_variant`) and ≥1 negative sample present on disk, and `evaluate_scanner.py --gold <this file> --scanner <this file>` reports precision = recall = 1.0 with zero FP/FN. |

`is_complete` is what FR-009/SC-003 mean by "full agreed vulnerability-class coverage" — it is
computed, not a field anyone sets by hand, so there is no way for the recorded status to drift
from the actual files on disk.

**Completion record (SC-003)**: When a language's `is_complete` first becomes true, its rollout
checkpoint task appends one line to `corpus/STATUS.md` — `<language>: complete (<date>)` — an
append-only log, never edited retroactively (consistent with the constitution's stance on not
silently rewriting published artifacts). This is the concrete "corpus completion record" SC-003
refers to, and the record `/speckit-analyze` finding E1 noted was otherwise unspecified; the
rollout order (FR-009) is enforced by task sequencing, and `STATUS.md` is simply where that
sequencing becomes a durable, checkable fact instead of only living in task-list history.

## Illustrative example (not exhaustive)

| cwe_id | slug | java | go | python |
|---|---|---|---|---|
| CWE-089 | sql-injection | ✓ | ✓ | ✓ |
| CWE-078 | os-command-injection | ✓ | ✓ | ✓ |
| CWE-502 | deserialization-of-untrusted-data | ✓ (readObject) | ✓ (gob/json edge cases) | ✓ (pickle) |
| CWE-798 | hardcoded-credentials | ✓ | ✓ | ✓ |
| CWE-787 | out-of-bounds-write | omitted | omitted | omitted |

The full class list per language is authored during implementation against the pinned CWE Top 25
edition (research.md #1), not enumerated here.
