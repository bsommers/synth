# Phase 0 Research: CodeFlows Partial-Credit Scoring & ATT&CK/ATLAS Mapping

## 1. Where does the gold "expected flow" come from?

- **Decision**: Add a new in-source marker, `SOURCE: CWE-XXX`, parallel to the existing
  `GOLD: CWE-XXX` sink marker, at the line where untrusted input enters each existing
  inter-procedural or cross-file depth sample (specs/005, specs/006). `generate_gold.py` collects
  it exactly like it collects `GOLD:` today (one marker per sample, contiguous-index validation
  reused) and, for depth-eligible findings only, emits a `codeFlows` array on that finding whose
  `threadFlows[0].locations` are `[source, sink]` — two `threadFlowLocation` entries pointing at
  the marker lines already validated for the sink.
- **Rationale**: Inspection of an existing sample
  (`corpus/python/cwe-089-sql-injection/vuln_interproc_1.py`) confirmed today's corpus records
  *only* the sink location; the untrusted-input line is identifiable to a human reader but not
  machine-readable. Storing the expected flow inside the gold SARIF itself (rather than a sidecar
  file or a second marker convention that lives outside SARIF) keeps Principle I's "gold SARIF is
  the single source of truth" literally true for this new dimension too, and reuses the exact
  parsing/validation machinery `generate_gold.py` already has for the sink marker.
- **Alternatives considered**:
  - *Sidecar JSON per language* (`corpus/<lang>/gold_flows.json`) — rejected: creates a second
    ground-truth artifact that could drift from `gold.sarif.json`, and SARIF's own `codeFlows`
    structure already exists for exactly this purpose (spec's own framing: score the scanner's
    `codeFlows` against something).
  - *Infer the source heuristically* (e.g. "first parameter of the entry function") — rejected:
    fragile across 6 languages' depth samples and silently wrong for any future depth sample whose
    source isn't the first line; an explicit marker costs one line per sample and is unambiguous.

## 2. Does "boundary crossing" need its own check, separate from endpoint matching?

- **Decision**: No — it is implied by correct endpoint matching, not computed separately. FR-005
  in the spec is satisfied as a consequence of Decision 1, not by additional logic.
- **Rationale**: Every depth sample is authored so its true source and true sink sit on opposite
  sides of the boundary the sample tests (different function for `interprocedural`, different file
  for `cross_file` — `specs/006-depth-all-languages/data-model.md`'s per-language boundary table).
  A scanner's reported flow can only match the gold source location if it actually traced back to
  that real, boundary-crossing origin; a flow that stays local to the sink's function has no way to
  coincide with a source marker placed in a different function or file. So requiring the reported
  flow's first step to match the gold source endpoint *is* the boundary check — a separate
  "did this flow cross a boundary" computation would be redundant with, and no stronger than, the
  endpoint match itself.
- **Alternatives considered**: Explicitly record each sample's function/file boundary as new gold
  metadata and check a reported flow crosses it — rejected as unnecessary complexity per the
  reasoning above; would duplicate what endpoint matching already guarantees.

## 3. How is a flow-fidelity outcome computed and classified?

- **Decision**: Because flow-fidelity scoring only ever applies to a finding that is *already* a
  baseline true positive (FR-002/Assumptions), the sink endpoint is guaranteed to match already.
  The only open question is the *source* endpoint, collapsing the outcome to three mutually
  exclusive, deterministic states per matched finding:
  - `no_flow_reported` — the scanner's result carries no `codeFlows`/`threadFlows` at all.
  - `flow_wrong_source` — at least one `codeFlows`/`threadFlows` object is present, but none of
    its reported threadFlows starts at a location matching the gold source (same `uri`, start line
    within the existing tolerance window).
  - `flow_matched` — at least one reported threadFlow starts at the gold source location (within
    tolerance) — its last location matching the gold sink is already guaranteed by the finding
    being a baseline TP.
  A single scanner result may report multiple `threadFlows` (branching hypotheses); the rule is
  "matched if **any** reported threadFlow's first step matches the gold source" — order-independent
  by construction, so re-running against the same input is always identical (Principle II).
- **Rationale**: A continuous weighted "partial credit" score (e.g. 0.5 for a half-right flow) was
  the framing in the original feature description, but there is nothing left to grade partially
  once the sink is already guaranteed correct — the source either matches or it doesn't. A
  three-state categorical outcome is simpler, fully deterministic with no arbitrary weight
  constants to justify or test, and still answers the motivating question directly: a sink-flagger
  scores `no_flow_reported` (or `flow_wrong_source` if it fabricates a flow) on every finding, a
  real taint tracer scores `flow_matched`.
- **Alternatives considered**: Continuous 0.0-1.0 scoring based on path-length overlap — rejected;
  no natural "path length" exists to compare against, since the gold flow is only ever two points
  (source, sink), never a full hop-by-hop reference path. Picking one canonical `threadFlow` (e.g.
  the first one) rather than "any matches" — rejected as arbitrary and order-dependent (violates
  Principle II if a scanner's JSON serialization order isn't stable across runs).

## 4. Where does the new scoring logic live?

- **Decision**: A new, self-contained script, `tools/score_codeflows.py`, following the precedent
  `tools/recall_by_shape.py` already set. It imports only the existing, unmodified
  `extract_findings_from_sarif` from `evaluate_scanner.py` for sink identity/matching, and adds its
  own extraction for `codeFlows`/`threadFlows` locations. `tools/evaluate_scanner.py` gains zero
  line changes from this feature.
- **Rationale**: This is the cheapest possible way to make Principle V's additivity requirement
  not just true but *structurally* true — there is no code path by which this feature could alter
  `evaluate_scanner.py`'s output, because that file is untouched. The same argument that justified
  `recall_by_shape.py` as a sibling script rather than a flag on the comparator applies identically
  here.
- **Alternatives considered**: Add a `--score-flows` flag to `evaluate_scanner.py` — rejected;
  even guarded behind a flag, it increases the risk surface of the one file the constitution
  singles out as needing the most stability, for no benefit over a sibling script.

## 5. How is the ATT&CK/ATLAS mapping stored and validated?

- **Decision**: A new Markdown table, `corpus/TECHNIQUE_MAPPING.md`, with columns
  `CWE | ATT&CK Technique(s) | ATLAS Technique(s) | Notes`, following the exact convention
  `corpus/TAXONOMY.md` already uses (a header-name-driven column reader, not a fixed index, per
  `generate_gold.py`'s existing `_load_needs_3rd_variant` precedent). A new pure-Python loader,
  `tools/technique_mapping.py`, parses it, validates every CWE class in `corpus/TAXONOMY.md` has an
  entry (an ATT&CK ID, an ATLAS ID, both, or an explicit `none` marker), and exposes a
  `--validate` CLI mode that exits non-zero if any class is missing.
- **Rationale**: Markdown-table-as-data is the existing convention in this repository
  (`TAXONOMY.md`'s `needs_3rd_variant` column, already read this way); introducing a JSON/YAML
  config file instead would add a second data-file convention for no benefit. Keeping the loader
  a separate module from `score_codeflows.py` lets User Story 2's acceptance scenarios 1-2
  (mapping completeness) be tested with no scanner SARIF involved at all.
- **Alternatives considered**: Store the mapping as a new column on `corpus/TAXONOMY.md` itself —
  rejected; that table is keyed by language-applicability concerns already, and a technique mapping
  is a language-independent property of the CWE class, better kept in its own table referenced by,
  not merged into, the taxonomy.

## 6. How does `score_codeflows.py` aggregate by technique (US2 acceptance scenario 3)?

- **Decision**: `score_codeflows.py` computes per-`rule_id` TP/FP/FN (reusing the same matching
  rule as `evaluate_scanner.py`, applied per rule_id instead of globally — mirroring
  `recall_by_shape.py`'s existing `by_class` breakdown pattern), then rolls those up under each
  CWE's mapped technique ID(s) using `tools/technique_mapping.py`'s loader, output as a
  `by_technique` section alongside the existing-style `by_class` and (for depth-eligible classes)
  flow-outcome sections.
- **Rationale**: Reuses an already-proven aggregation shape (`recall_by_shape.py`'s `by_class` /
  `by_shape` / `overall` structure) rather than inventing a new one, keeping the new tool's output
  predictable to anyone already familiar with the existing sibling tool.
- **Alternatives considered**: A third, separate tool just for technique aggregation — rejected;
  it would need to re-derive the same per-rule_id TP/FP/FN that flow scoring already computes,
  duplicating work for no isolation benefit (unlike the evaluate_scanner/recall_by_shape split,
  which exists specifically to protect the baseline file).

## 7. Regenerating gold files: hash-pin update

- **Decision**: After adding `SOURCE:` markers and extending `generate_gold.py`, regenerate all six
  languages' `gold.sarif.json` in the same change, and update all six pinned hashes in
  `tests/contract/test_gold_files_unchanged.py` with a comment explaining the change (adding
  `codeFlows` to depth-eligible findings; no finding added, removed, or relocated), following the
  exact pattern already used when `005`/`006` moved these hashes.
- **Rationale**: This is what the constitution's "gold files are versioned artifacts... corrections
  require a new version and a note on what changed and why" already prescribes, and what the
  hash-pin test's own docstring describes as its intended lifecycle.
- **Alternatives considered**: None — this is the established, only sanctioned mechanism in this
  repository for an intentional gold-file content change.
