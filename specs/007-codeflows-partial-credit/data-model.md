# Phase 1 Data Model: CodeFlows Partial-Credit Scoring & ATT&CK/ATLAS Mapping

Extends `005-interprocedural-depth/data-model.md` and `006-depth-all-languages/data-model.md`.
Every change below is additive to the gold data and to the corpus source files; no existing field,
finding, or sample is modified in meaning.

## Sample (extended)

| Field | Type | Notes |
|---|---|---|
| every field from `005`/`006` | — | Unchanged. |
| `source_marker_line` | integer, present iff `depth_shape != single_function` | **New**. The line carrying the new `SOURCE: CWE-XXX` marker — the untrusted-input location for this sample's flow. Exactly one per depth sample, mirroring the existing one-`GOLD:`-marker-per-sample rule. `single_function` samples never carry this marker: they have no depth-eligible flow to record a source for (`is_flow_bearing`'s single-function samples are excluded from Depth Sample status entirely, per `005`). |

## Gold Flow (new entity)

The expected source-to-sink path for one depth-eligible gold finding, recorded as a `codeFlows`
array on that finding in `gold.sarif.json` — not a new file, an additive field on existing SARIF
result objects.

| Field | Type | Notes |
|---|---|---|
| `rule_id` | string | The CWE ID of the finding this flow belongs to — matches the existing finding's `ruleId`. |
| `source_uri`, `source_line` | string, integer | Location of the `SOURCE:` marker. For `interprocedural` samples, the same file as the sink; for `cross_file` samples, a different file within the same group. |
| `sink_uri`, `sink_line` | string, integer | Unchanged — the existing finding's own location, already present today. |

**Validation rules**:

- A `codeFlows` array is present on a gold finding **if and only if** that finding came from a
  Depth Sample (`interprocedural` or `cross_file`) — `single_function` findings gain no
  `codeFlows` field, keeping today's structure for the majority of the corpus untouched.
- `generate_gold.py` MUST reject a depth sample carrying zero or more than one `SOURCE:` marker,
  identical in spirit to the existing exactly-one-`GOLD:`-marker rule.
- Regenerating `gold.sarif.json` under this feature MUST NOT add, remove, or relocate any existing
  finding — only add the `codeFlows` field to findings that already exist. This is what makes the
  one-time, all-six-languages hash-pin update (research.md #7) a single, reviewable, additive diff.

## Reported Flow (new entity, scanner-provided — not corpus data)

A `codeFlows[].threadFlows[]` object as found in a **scanner's** SARIF output, read but never
authored by this repository.

| Field | Type | Notes |
|---|---|---|
| `first_location` | (uri, line) | The first `threadFlowLocation`'s physical location in one reported `threadFlow`. |
| `last_location` | (uri, line) | The last `threadFlowLocation`'s physical location in the same reported `threadFlow`. |

No validation rules apply — a scanner's reported flow can be malformed, empty, or absent, and
`score_codeflows.py` MUST handle all three without raising (FR-011).

## Flow Outcome (new entity — computed, not stored)

The per-finding classification `score_codeflows.py` computes for each baseline-TP finding on a
Depth Sample.

| Value | Meaning |
|---|---|
| `no_flow_reported` | The matched scanner result has no `codeFlows`/`threadFlows` object at all. |
| `flow_wrong_source` | At least one `codeFlows`/`threadFlows` object is present, but no reported `threadFlow`'s `first_location` matches the Gold Flow's `source_uri`/`source_line` within the existing line-tolerance window. |
| `flow_matched` | At least one reported `threadFlow`'s `first_location` matches the Gold Flow's source (within tolerance). The sink endpoint is guaranteed already, by construction, since Flow Outcome is only computed for findings that already qualify as a baseline TP (research.md #3). |

**Validation rule**: Flow Outcome is computed **only** for findings that (a) are a baseline TP
under the existing `evaluate_scanner.py` matching rule, reproduced (not imported as scoring logic)
in `score_codeflows.py`, and (b) belong to a sample with a Gold Flow. A finding failing either
condition contributes to `evaluate_scanner.py`'s existing FP/FN counts as it already does today,
and is simply excluded from the flow-fidelity report — never scored as a fourth, implicit outcome.

## Technique Mapping (new entity)

One row of `corpus/TECHNIQUE_MAPPING.md` per CWE class in `corpus/TAXONOMY.md`.

| Field | Type | Notes |
|---|---|---|
| `cwe_id` | string | Foreign key to `corpus/TAXONOMY.md`'s `CWE` column. |
| `attck_techniques` | list of string, may be empty | Zero or more MITRE ATT&CK technique IDs (e.g. `T1190`). |
| `atlas_techniques` | list of string, may be empty | Zero or more MITRE ATLAS technique IDs (e.g. `AML.T0010`). |
| `note` | string, optional | Free text — e.g. why a class has no mapping, or why it maps to both frameworks. |

**Validation rules**:

- Every `cwe_id` in `corpus/TAXONOMY.md` MUST have exactly one row in `corpus/TECHNIQUE_MAPPING.md`
  (FR-007/SC-002).
- A row MUST have at least one non-empty ID list, **or** an explicit `none` marker in `note` —
  `tools/technique_mapping.py --validate` MUST fail loudly on a row with both lists empty and no
  `none` marker, rather than silently treating it as unmapped.
- `attck_techniques`/`atlas_techniques` entries MUST match their respective ID syntax
  (`T####`/`T####.###` for ATT&CK; `AML.T####` for ATLAS) — a structural check, not a live lookup
  against MITRE's own data (no network dependency, per Principle III's CLI/CI-native design).

## Illustrative example (not exhaustive — full table authored in `corpus/TECHNIQUE_MAPPING.md`)

| cwe_id | attck_techniques | atlas_techniques | note |
|---|---|---|---|
| CWE-089 | T1190 | — | SQL injection via exploited public-facing app |
| CWE-078 | T1059 | — | OS command injection maps to command/script execution |
| CWE-502 | T1055 | AML.T0010 | Deserialization is also an ML supply-chain vector — constitution's own worked example |
| CWE-798 | T1552 | — | Hardcoded credentials |
| CWE-276 | — | — | note: none — a default-permissions mode has no clean ATT&CK/ATLAS technique; recorded explicitly, not omitted |

The full per-class table, covering every CWE in `corpus/TAXONOMY.md`, is authored in
`corpus/TECHNIQUE_MAPPING.md` during implementation, consistent with how every prior feature
deferred its full table to the relevant corpus data file.
