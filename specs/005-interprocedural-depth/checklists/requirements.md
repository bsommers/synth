# Specification Quality Checklist: Inter-procedural and Cross-File Corpus Depth

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-09-06
**Feature**: [spec.md](../spec.md)

## Content Quality

- [X] No implementation details (languages, frameworks, APIs)
- [X] Focused on user value and business needs
- [X] Written for non-technical stakeholders
- [X] All mandatory sections completed

## Requirement Completeness

- [X] No [NEEDS CLARIFICATION] markers remain
- [X] Requirements are testable and unambiguous
- [X] Success criteria are measurable
- [X] Success criteria are technology-agnostic (no implementation details)
- [X] All acceptance scenarios are defined
- [X] Edge cases are identified
- [X] Scope is clearly bounded
- [X] Dependencies and assumptions identified

## Feature Readiness

- [X] All functional requirements have clear acceptance criteria
- [X] User scenarios cover primary flows
- [X] Feature meets measurable outcomes defined in Success Criteria
- [X] No implementation details leak into specification

## Notes

- Items marked incomplete require spec updates before `/speckit-clarify` or `/speckit-plan`.
- On "no implementation details": as with `002`, `003`, and `004`, this corpus's *domain* is source
  code, so naming sample shapes and the per-class taxonomy is domain vocabulary rather than
  implementation leakage. The spec deliberately does not name the pilot language, the file-naming
  scheme, or the tool functions being changed — those are `plan.md`/`research.md` decisions. The
  feature description's references to specific files were translated into capability requirements
  (FR-003/FR-004 describe *what must become possible*, not which line to edit).
- Zero [NEEDS CLARIFICATION] markers were needed. The one genuinely open design question the feature
  description raised — how a multi-file sample's gold finding is expressed — is resolved in
  Assumptions with its rationale (sink-only, single location), because a defensible default exists
  and it is what keeps this feature independent of the deferred partial-credit scoring work. It is
  called out as the central decision so a reviewer can challenge it directly.
- Two scope boundaries are stated rather than assumed, since both materially bound the work:
  partial-credit `codeFlows` scoring stays deferred (Assumptions), and only one pilot language is in
  scope (FR-011).

## Revision log (post-review, 2026-09-06)

Three items were flagged for decision before implementation and resolved; the spec was revised
accordingly and re-validated against every item above.

1. **Variant-count contract change dropped.** FR-003/FR-004 previously required relaxing the
   generator's exact variant check to a minimum and converting a taxonomy boolean to an integer.
   Testing showed depth samples never interact with that check (they use distinct filenames, so they
   are never collected as variants), making the change unnecessary. FR-003/FR-004 now require the
   opposite — that depth samples form a separate category leaving the existing requirement untouched.
   This removed the only change that would have touched all six language corpora at once.
2. **FR-007a added.** Path-Sanitized Negatives must place the sanitizer in a different function from
   the sink. Without it, a scanner doing purely local sanitizer-aware pattern matching — what real
   rule engines actually implement — could avoid the false positive with no cross-boundary reasoning,
   hollowing out the requirement.
3. **SC-003 reformulated; SC-009 added.** SC-003 previously claimed an aggregate recall drop, which
   is confounded: the scanners already benchmarked against this corpus miss most findings for reasons
   unrelated to depth. It now requires per-shape recall measured against a real scanner, holding the
   class set fixed. SC-009 is new and requires publishing the measured score of a pure sink-flagging
   scanner, so the known limit of the sink-only design is a number rather than a prose caveat.

All 16 checklist items were re-checked after these revisions and still pass. The revised spec has a
strictly smaller change surface than the original.
