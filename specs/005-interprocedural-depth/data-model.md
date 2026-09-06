# Phase 1 Data Model: Inter-procedural and Cross-File Corpus Depth

Extends `001-java-go-python-corpus/data-model.md`'s entities, as already extended by `002`, `003`,
and `004`. Like those three, every change below is **additive** — an earlier draft changed the shape
of an existing field, and that was dropped (research.md §3) once testing showed it was unnecessary.

## VulnerabilityClass (extended)

| Field | Type | Notes |
|---|---|---|
| `cwe_id`, `slug`, `name` | string | Unchanged. |
| `applicable_languages` | set of `{java, go, python, rust, zig, c}` | Unchanged. |
| `omission_reason` | string, optional | Unchanged. |
| `needs_3rd_variant` | boolean | **Unchanged** — keeps its name, its boolean type, and its exact-equality enforcement. Depth samples are a separate category (see `Sample.depth_shape` below) and are never counted against it, so this field needs no modification for this feature. An earlier draft proposed replacing it with an integer `min_vulnerable_variants` and relaxing the check to a floor; that was tested, found unnecessary, and dropped (research.md §3). |
| `requires_unsafe_boundary_negative` | boolean | Unchanged — Rust's field (`002`). |
| `requires_safety_boundary_negative` | boolean | Unchanged — Zig's field (`003`). |
| `requires_dangerous_function_negative` | boolean | Unchanged — C's field (`004`). |
| `is_flow_bearing` | boolean | **New**. `true` when the class's flaw is an untrusted source reaching a dangerous sink, and therefore eligible for Depth Samples. `false` when the flaw is a missing check, an absent guard, a hardcoded constant, or an ordering error — these have no source-to-sink path to lengthen (research.md §5, FR-006). Language-independent: it is a property of the weakness, not of any one language's expression of it. |

**Why `is_flow_bearing` is not per-language**: unlike the three boundary flags above — which exist
precisely *because* each language routes danger through a different construct — whether a weakness
consists of a data flow is a property of the weakness itself. CWE-089 is a flow in every language;
CWE-798 is a constant in every language. Recording it once avoids six columns that would always
agree.

## Sample (extended)

| Field | Type | Notes |
|---|---|---|
| `language` | `java \| go \| python \| rust \| zig \| c` | Unchanged. |
| `cwe_id` | string | Unchanged. |
| `kind` | `vulnerable \| negative` | Unchanged. A Path-Sanitized Negative is still `kind = negative`, following the precedent set for every prior boundary-negative subtype. |
| `depth_shape` | `single_function \| interprocedural \| cross_file` | **New**. `single_function` describes every sample that existed before this feature and remains the default. Encoded in the filename so a reviewer reads it off the listing without consulting the taxonomy (FR-010/SC-002). **Only `single_function` samples count toward `VulnerabilityClass.needs_3rd_variant`**; the two depth shapes are collected as a separate category and are never counted against that check (FR-003, research.md §3). |
| `variant_index` | integer, ≥ 1 | Unchanged in meaning; now indexed per `depth_shape` rather than per class, so `vuln_variant_1` and `vuln_interproc_1` coexist. |
| `file_path` | string | **Extended**, by `depth_shape`: `single_function` → `<class>/vuln_variant_N.<ext>` or `<class>/negative_N.<ext>` (unchanged); `interprocedural` → `<class>/vuln_interproc_N.<ext>` or `<class>/negative_interproc_N.<ext>`; `cross_file` → a **directory** `<class>/vuln_crossfile_N/` or `<class>/negative_crossfile_N/` containing two or more files. |
| `marker_line` | integer, optional | Unchanged for single-file shapes. For `cross_file`, the marker lives in whichever file contains the sink; see the Multi-File Sample Group rule below. |
| `negative_subtype` | `ordinary \| unsafe_boundary \| safety_boundary \| dangerous_function \| path_sanitized` | **Extended**: joined by `path_sanitized`, meaningful only for `kind = negative` on a class where `is_flow_bearing` is `true`. Such a sample carries a real untrusted-source-to-sink flow that crosses the same boundary as its class's depth samples, neutralized by a sanitizing transformation on the path (research.md §6). |

## Multi-File Sample Group (new entity)

The set of files that together constitute one `cross_file` Sample.

| Field | Type | Notes |
|---|---|---|
| `group_path` | string | The directory, e.g. `corpus/python/cwe-089-sql-injection/vuln_crossfile_1/`. |
| `files` | list of paths, length ≥ 2 | Every file in the directory. Order is irrelevant to the generator; ordering is not part of the ground truth. |
| `sink_file` | path | The one file containing the sink, and therefore the one carrying the `GOLD:` marker. |
| `marker_line` | integer | Line of the marker within `sink_file`; the finding is recorded on the following line, identical to the existing single-file rule. |

**Validation rules**:

- A `vuln_crossfile_N/` group MUST contain **exactly one** `GOLD:` marker across all of its files
  combined. Two markers in one group is an error, not two findings — the group is one logical
  vulnerability (FR-012).
- The group MUST contain at least two files, or it is not cross-file and should be an
  `interprocedural` sample instead.
- A `negative_crossfile_N/` group MUST contain **no** marker in any file, identical to the existing
  negative-sample rule.
- The group produces **exactly one** gold finding, located in `sink_file` (research.md §1). No
  finding is recorded for any other file in the group, including the one containing the untrusted
  source.

## Validation rules (Sample, extended)

All rules from `001`–`004` apply **entirely unchanged**, including the exact-equality check on a
class's `single_function` vulnerable variants. This feature adds rules; it relaxes none.

- **New**: a class's `needs_3rd_variant` check counts only `single_function` samples. Depth samples
  are collected separately and never affect it (FR-003).
- **New**: for any class where `is_flow_bearing` is `true` **and** at least one Depth Sample exists,
  at least one negative sample MUST have `negative_subtype = path_sanitized` (FR-007).
- **New**: a `path_sanitized` negative MUST still contain the boundary-crossing flow. A sample that
  removes the flow rather than sanitizing it is an `ordinary` negative and does not satisfy the rule
  above — asserted by contract test, not left to review, exactly as `004` did for its
  `dangerous_function` subtype.
- **New**: in a `path_sanitized` negative, the sanitizing transformation MUST be applied in a
  **different function** from the sink (FR-007a). A sanitizer adjacent to the sink can be recognized
  by purely local pattern matching — which is what real rule engines with sanitizer support actually
  do — letting a scanner dodge the false positive without any cross-boundary reasoning, and
  hollowing out the sample's purpose. Also asserted by contract test.
- **New**: a class where `is_flow_bearing` is `false` MUST NOT carry Depth Samples (FR-006). There is
  no source-to-sink path to lengthen, so such a sample would add reading burden without adding
  discriminating power.

## Illustrative example (not exhaustive — full table authored in `corpus/TAXONOMY.md`)

| cwe_id | slug | is_flow_bearing | needs_3rd_variant | Depth shapes authored (Python pilot) |
|---|---|---|---|---|
| CWE-089 | sql-injection | true | yes (unchanged) | interprocedural + cross-file + path-sanitized negative |
| CWE-078 | os-command-injection | true | yes (unchanged) | interprocedural + cross-file + path-sanitized negative |
| CWE-079 | cross-site-scripting | true | yes (unchanged) | interprocedural + cross-file + path-sanitized negative |
| CWE-022 | path-traversal | true | no (unchanged) | interprocedural + cross-file + path-sanitized negative |
| CWE-502 | deserialization-of-untrusted-data | true | no (unchanged) | interprocedural + path-sanitized negative |
| CWE-918 | ssrf | true | no (unchanged) | interprocedural + path-sanitized negative |
| CWE-798 | hardcoded-credentials | **false** | no (unchanged) | **none** — a hardcoded constant has no untrusted source, so there is no flow to lengthen |
| CWE-862 | missing-authorization | **false** | no (unchanged) | **none** — the flaw is a missing check, not a data movement |
| CWE-276 | incorrect-default-permissions | **false** | no (unchanged) | **none** — the flaw is a constant permission mode |

Every `needs_3rd_variant` value above is marked "unchanged" deliberately: this feature adds a column
(`is_flow_bearing`) and a sample category, and modifies no existing per-class value anywhere in the
taxonomy.

The full per-class table, including `is_flow_bearing` for all 25 taxonomy rows and the Python
pilot's depth coverage, is authored in `corpus/TAXONOMY.md` during implementation — consistent with
how every prior feature deferred its full table to that file.
