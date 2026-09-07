# Feature Specification: CodeFlows Partial-Credit Scoring & ATT&CK/ATLAS Mapping

**Feature Branch**: `007-codeflows-partial-credit`

**Created**: 2026-09-07

**Status**: Draft

**Input**: User description: "Add SARIF codeFlows partial-credit scoring to the comparator, bundled with mapping the corpus's CWE classes onto MITRE ATT&CK and MITRE ATLAS technique IDs. Motivation: today only precision separates a real taint-tracking scanner from a sink-flagger, because a scanner that reports every sink and follows nothing still gets full recall against the inter-procedural/cross-file depth samples added in specs/005 and specs/006. This closes that gap by scoring the multi-hop codeFlows a SARIF-emitting taint engine (e.g. flowscope) reports, giving partial credit for flows that reach the sink but miss the true source, or vice versa, rather than a binary hit/miss on the sink location alone. Scope boundary for what's in vs. out is recorded in specs/001-java-go-python-corpus/research.md #5. This touches evaluate_scanner.py, the comparator's scoring logic, which per constitution Principle IV requires test-first development, non-negotiably."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Score how much of the true flow a scanner actually traced (Priority: P1)

A benchmark maintainer runs the comparator against a scanner's SARIF output for one of the
inter-procedural or cross-file depth samples (specs/005, specs/006). The scanner's SARIF includes
a `codeFlows`/`threadFlows` path claiming to explain how the untrusted source reaches the flagged
sink. The maintainer wants a score that reflects whether the reported path actually starts at the
gold source and ends at the gold sink — not just whether the sink location was flagged at all —
so that a scanner which reports every sink with no real dataflow analysis can be told apart from
one that reconstructs the genuine path.

**Why this priority**: This is the entire motivation for the feature. Today, on the depth
samples, a scanner that flags every candidate sink with no flow analysis gets identical recall to
one that performs real taint tracking (SCANNER_COMPARISON.md's documented limit). Without this,
the corpus cannot show the difference its own depth samples were built to reveal.

**Independent Test**: Run the comparator against two fixture SARIF files for the same depth
sample — one with no `codeFlows` at all (a sink-flagger) and one with a `codeFlows` path whose
first location matches the gold source and whose last location matches the gold sink — and
confirm the two runs produce different flow-fidelity scores while both produce the identical
baseline TP for that sink.

**Acceptance Scenarios**:

1. **Given** a scanner's SARIF result for a depth sample with a `codeFlows` path whose first
   step's location matches the gold source and whose last step's location matches the gold sink
   (within the existing line tolerance), **When** the comparator scores it, **Then** the finding
   receives full flow-fidelity credit in addition to its existing baseline TP.
2. **Given** a scanner's SARIF result for the same depth sample with a `codeFlows` path whose
   last step matches the gold sink but whose first step does not match the gold source (e.g. it
   starts mid-function, or at an unrelated location), **When** the comparator scores it, **Then**
   the finding keeps its existing baseline TP but receives less than full flow-fidelity credit.
3. **Given** a scanner's SARIF result with no `codeFlows`/`threadFlows` object at all for a
   sink it flagged, **When** the comparator scores it, **Then** the finding keeps its existing
   baseline TP/FP/FN classification unchanged and receives no flow-fidelity credit (not a
   penalty — the scanner simply made no flow claim to evaluate).
4. **Given** two scanners' SARIF results with identical sink-level recall on the depth samples,
   one with faithful `codeFlows` paths and one with none, **When** both are scored, **Then** the
   flow-fidelity report ranks them differently even though their baseline precision/recall/F1 are
   identical.

---

### User Story 2 - Map each vulnerability class to its MITRE ATT&CK / ATLAS technique (Priority: P2)

A benchmark maintainer wants every CWE class in the corpus's taxonomy annotated with the MITRE
ATT&CK technique ID it corresponds to (and, for classes with adversarial-ML relevance, the
MITRE ATLAS technique ID as well), so results can be reported and rolled up by technique rather
than only by CWE number, and compared against other MITRE-technique-indexed data.

**Why this priority**: This is independently valuable — reporting by technique ID is useful even
before any scanner emits `codeFlows` — but it is lower priority than User Story 1 because it adds
a labeling/reporting capability rather than closing the recall-blindness gap that motivated this
feature.

**Independent Test**: Produce the technique mapping for the full corpus taxonomy and confirm
every existing CWE class in `corpus/TAXONOMY.md` has an entry that is either a valid ATT&CK
technique ID, a valid ATLAS technique ID, both, or an explicit "no applicable mapping" marker —
verifiable without running any scanner.

**Acceptance Scenarios**:

1. **Given** the corpus's CWE taxonomy, **When** the mapping is produced, **Then** every class
   is labeled with at least one MITRE ATT&CK technique ID, at least one MITRE ATLAS technique ID,
   or an explicit "no applicable mapping" marker — no class is silently omitted.
2. **Given** a CWE class with clear adversarial-ML relevance (e.g. an insecure-deserialization
   class), **When** the mapping is produced, **Then** it carries an ATLAS technique ID in
   addition to (or instead of) an ATT&CK one.
3. **Given** the comparator's output for a scan, **When** a maintainer requests results grouped
   by technique, **Then** each reported group shows which CWE classes/technique IDs it aggregates
   and their combined TP/FP/FN.

---

### User Story 3 - Existing benchmark numbers stay unchanged for scanners with no flow data (Priority: P3)

A benchmark maintainer re-runs the comparator against SARIF outputs already used to produce the
published tables in `docs/SCANNER_COMPARISON.md` (from scanners with no `codeFlows` support) and
confirms every existing precision/recall/F1 number is bit-for-bit identical to before this
feature shipped.

**Why this priority**: The constitution requires this extension to be strictly additive to the
baseline scoring contract. It is lower priority to *verify* than to *build* User Story 1, but it
gates whether this feature is safe to ship at all.

**Independent Test**: Re-run the comparator on the exact fixture inputs behind the current
`docs/SCANNER_COMPARISON.md` tables and diff the JSON output against the pre-feature output;
the diff must be empty apart from the addition of new, clearly-separate flow-fidelity fields.

**Acceptance Scenarios**:

1. **Given** a scanner's SARIF with no `codeFlows`/`threadFlows` anywhere in it, **When** scored
   before and after this feature ships, **Then** TP, FP, FN, precision, recall, and F1 are
   identical in both runs.
2. **Given** the existing four-scanner benchmark fixtures behind `docs/SCANNER_COMPARISON.md`,
   **When** re-scored after this feature ships, **Then** the published precision/recall/F1
   numbers in that document remain accurate without edits.

---

### Edge Cases

- What happens when a scanner reports a `codeFlows` path for a *single-function* sample that has
  no depth variant (source and sink are already in the same function)? The comparator must not
  award or penalize flow-fidelity for classes where the corpus never asked for a flow.
- What happens when a `codeFlows` object contains multiple `threadFlows` (branching candidate
  paths) for the same result? The comparator must have a defined, deterministic rule for which
  path(s) it evaluates rather than an implementation-order-dependent pick.
- What happens when a reported flow's intermediate steps stay within a single function/file even
  though the gold sample's flaw specifically crosses a function or file boundary? Because depth
  samples place the true source and true sink on opposite sides of the boundary, a flow staying
  local to the sink's function cannot match the remote gold source location and will be classified
  as `flow_wrong_source`.
- What happens when the flagged sink is itself a false positive (no matching gold finding at
  all)? Flow-fidelity scoring must not apply to non-matched findings — it only refines credit for
  findings that already qualify as a baseline TP.
- What happens when a gold sample's expected source-to-sink path is ambiguous (more than one
  documented untrusted origin reaches the same sink)? The comparator needs a defined match rule
  (e.g. any documented source counts) rather than silently picking one.
- What happens when a CWE class has no defensible ATT&CK or ATLAS mapping? It must be recorded as
  explicitly unmapped, never forced into an approximate mapping that would misrepresent it.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The comparator MUST recognize `codeFlows`/`threadFlows` structures in a scanner's
  SARIF output when present, without requiring scanner-specific pre-processing, per SARIF v2.1.0.
- **FR-002**: For each baseline true-positive finding on a sample with a defined gold flow (the
  depth samples from specs/005 and specs/006), the comparator MUST compute a flow-fidelity score
  reflecting whether the reported path's endpoints match the gold source and gold sink locations
  (within the existing tolerance window).
- **FR-003**: Flow-fidelity scoring MUST be strictly additive: it MUST NOT alter the baseline
  TP/FP/FN classification or the existing precision/recall/F1 computation, whether or not
  flow data is present, matching, or absent.
- **FR-004**: The comparator MUST distinguish, for a matched finding, between "no flow data
  reported," "flow reported but does not reach the gold source/sink," and "flow reported and
  matches" as three distinct, separately reportable outcomes.
- **FR-005**: The comparator MUST verify boundary traversal on depth samples through source-to-sink
  endpoint verification: because depth samples place the source and sink on opposite sides of the
  required boundary, matching both the gold source and gold sink locations ensures the flow
  traverses the inter-procedural or cross-file boundary.
- **FR-006**: The system MUST provide an explicit, versioned, configurable mapping from each CWE
  class in `corpus/TAXONOMY.md` to one or more MITRE ATT&CK technique IDs and/or MITRE ATLAS
  technique IDs, stored as data rather than as inline conditional logic in the matching loop.
- **FR-007**: Every CWE class in the corpus taxonomy MUST have a mapping entry — either a valid
  ATT&CK ID, a valid ATLAS ID, both, or an explicit no-mapping marker — with no class silently
  omitted.
- **FR-008**: The comparator MUST support producing results aggregated by mapped technique ID, in
  addition to the existing per-class results, as a machine-readable output.
- **FR-009**: All new scoring capability MUST be reachable from the existing CLI with explicit,
  documented arguments (per the CLI-first principle already governing this tool) — no new
  capability may exist only as an internal function.
- **FR-010**: Given the same gold SARIF, scanner SARIF, and configuration, the comparator MUST
  produce identical flow-fidelity and technique-aggregated output on every run (no dependence on
  iteration order, wall-clock time, or randomness).
- **FR-011**: The scoring logic changes MUST be covered by tests written and shown to fail
  against the prior implementation before the fix lands, including: a scanner SARIF with no
  `codeFlows` at all, a flow matching both endpoints (`flow_matched`), a flow matching only the sink
  endpoint (`flow_wrong_source`, e.g. local to the sink function), a scanner finding matching only
  the source location (excluded as a non-TP), multiple `threadFlows` on one result, and a sample
  with no defined gold flow (single-function class).

### Key Entities

- **Gold Flow**: The expected source-to-sink path recorded for a depth sample (specs/005,
  specs/006) — a source location, a sink location, and (where applicable) the function/file
  boundary the flaw is required to cross.
- **Reported Flow**: The `codeFlows`/`threadFlows` path a scanner includes with a SARIF result,
  representing its claim about how untrusted data reached the flagged sink.
- **Flow-Fidelity Score**: A new, additive score per matched finding capturing whether its
  reported flow's endpoints and boundary-crossing match the gold flow — reported separately from,
  and never altering, the existing TP/FP/FN/precision/recall/F1 numbers.
- **Technique Mapping**: An explicit, versioned record associating a CWE class with zero or more
  MITRE ATT&CK and/or MITRE ATLAS technique IDs, or an explicit no-mapping marker.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Given two scanners with identical sink-detection recall on the depth samples, a
  maintainer can produce a report in which their flow-fidelity scores differ whenever their
  actual flow-tracing behavior differs — recall alone stops being the only lens.
- **SC-002**: 100% of CWE classes in the corpus taxonomy carry an explicit technique mapping (an
  ATT&CK ID, an ATLAS ID, both, or a recorded no-mapping marker) — zero classes left unlabeled.
- **SC-003**: Re-scoring every scanner SARIF fixture behind the current `docs/SCANNER_COMPARISON.md`
  tables after this feature ships produces byte-identical baseline TP/FP/FN/precision/recall/F1
  numbers to before the feature shipped.
- **SC-004**: The full set of test cases enumerated in FR-011 exists, is demonstrated to fail
  against the pre-feature comparator, and passes after the change — reviewable as evidence that
  Principle IV's test-first requirement was honored.
- **SC-005**: A maintainer can produce the flow-fidelity and technique-aggregated report for any
  language's depth samples with a single documented CLI invocation (`python tools/score_codeflows.py --gold <gold> --scanner <scanner>`),
  with output in the same machine-readable JSON style as the existing comparator output.

## Assumptions

- Flow-fidelity scoring applies only to findings that already qualify as a baseline true positive
  under the existing sink-proximity matching (Principle I's gold-standard matching is unchanged);
  it never creates a TP, FP, or FN on its own.
- Flow-fidelity scoring is scoped to samples with a defined gold flow — today, the inter-procedural
  and cross-file depth samples from specs/005-interprocedural-depth and
  specs/006-depth-all-languages. Single-function samples have no gold flow to score against and
  are excluded rather than scored as automatic mismatches.
- The gold flow's source and sink locations for existing depth samples can be derived from data
  already recorded for those samples (their known source/sink pair and, where relevant, the
  function/file boundary crossed); this feature does not require re-authoring the depth corpus,
  only adding the ability to score against it.
- Where a `codeFlows` object contains multiple `threadFlows`, the comparator evaluates them
  against a defined, deterministic rule (e.g. best-matching path counts) rather than an
  arbitrary or first-encountered one, satisfying Principle II's determinism requirement; the
  exact rule is a design decision for the planning phase, not this specification.
- MITRE ATT&CK is the default mapping target for corpus classes generally; MITRE ATLAS is used
  additionally for classes with clear adversarial-ML relevance (the constitution's own example is
  CWE-502 deserialization). A class may map to one, both, or neither framework.
- This feature does not require any specific scanner (including flowscope) to exist or be
  benchmarked yet — it defines how the comparator scores `codeFlows` when present, independent of
  which scanner produces them, consistent with the corpus/tool separation already recorded in
  `docs/PURPOSE.md`.
