---

description: "Task list for feature implementation"
---

# Tasks: Java, Go & Python Synthetic Vulnerability Corpus

**Input**: Design documents from `/specs/001-java-go-python-corpus/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md (all present)

**Tests**: Included. The constitution's Principle IV ("Test-First for Scoring Logic") is
NON-NEGOTIABLE for anything affecting TP/FP/FN classification, so the comparator and gold
generator get failing tests written before their implementation.

**Organization**: Tasks are grouped by user story (Java P1, Go P2, Python P3) per spec.md.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1 = Java, US2 = Go, US3 = Python)
- File paths are exact and relative to the repository root.

## ⚠️ Rollout override (constitution: Corpus Scope & Language Rollout)

Unlike the usual assumption that user-story phases can run in parallel, **this feature's phases
are strictly sequential**: Phase 4 (Go/US2) MUST NOT start until Phase 3 (Java/US1) reaches its
checkpoint, and Phase 5 (Python/US3) MUST NOT start until Phase 4 (Go/US2) reaches its
checkpoint. Tasks within one language's phase are still freely parallelizable ([P]).

---

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create the repository structure: `corpus/java/`, `corpus/go/`, `corpus/python/`,
      `tools/`, `tests/unit/`, `tests/contract/`, `tests/fixtures/` per plan.md's Project
      Structure.
- [X] T002 [P] Add a `pyproject.toml` (or `requirements-dev.txt`) at the repo root declaring
      `pytest` as the sole dev dependency, with `testpaths = ["tests"]` configured, per plan.md's
      Technical Context (stdlib-only tooling).
- [X] T003 [P] Add `.gitignore` entries for Java/Go/Python build artifacts (`*.class`, compiled Go
      binaries, `__pycache__/`, `*.pyc`) so `corpus/` stays source-only.

---

## Phase 2: Foundational (Blocking Prerequisites)

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T004 Author `corpus/TAXONOMY.md`: pin the CWE Top 25 edition in use (2023 MITRE/CISA list)
      and record the full per-language applicability table from data-model.md's
      `VulnerabilityClass` entity — all 25 classes × {java, go, python}, with an
      `omission_reason` for every class marked not-applicable to a language (e.g. raw
      memory-corruption classes have no idiomatic equivalent in these memory-managed languages)
      and a `needs_3rd_variant` yes/no column per research.md #4 (default `no` = exactly 2
      variants required; `yes` = exactly 3). This table is the authoritative source every
      subsequent directory name and variant count derives from. Also create `corpus/STATUS.md`
      as an empty append-only log with a one-line header comment explaining its purpose (SC-003;
      data-model.md "Completion record").
- [X] T005 [P] Write failing unit tests for the comparator's matching/metric logic in
      `tests/unit/test_evaluate_scanner.py`: empty gold/scanner sets, duplicate `rule_id`+`uri`
      pairs, exact tolerance-boundary off-by-one, multiple scanner findings competing for one
      gold finding, and missing/malformed `startLine` — per constitution Principle IV and
      `contracts/cli-evaluate.md`.
- [X] T006 [P] Write failing unit tests for the gold-marker parser/generator in
      `tests/unit/test_generate_gold.py`: marker CWE id mismatched with its directory, a
      vulnerable sample with zero or multiple markers, a negative sample containing a marker,
      non-contiguous `variant_index` values, a class's variant count not matching its required 2
      (or 3 if flagged), byte-identical output on a repeated run with no source changes, and the
      SARIF v2.1.0 structural-validation cases from research.md #7 (missing `$schema`/`version`,
      empty `runs`, missing `tool.driver.name`, a result missing `ruleId` or a location field) —
      per `contracts/marker-format.md` and `contracts/cli-generate.md`.
- [X] T007 Implement `tools/evaluate_scanner.py` to satisfy T005 (argparse CLI, JSON to stdout,
      exit codes, matching rule, all per `contracts/cli-evaluate.md`). Depends on: T005.
- [X] T008 Implement `tools/generate_gold.py` to satisfy T006 (marker parsing/validation, variant
      count enforcement, SARIF v2.1.0 emission sorted by `(uri, start_line, rule_id)`, and the
      structural validation pass from research.md #7 run before the file is written — per
      `contracts/marker-format.md` and `contracts/cli-generate.md`). Depends on: T006.
- [X] T009 Write `tests/contract/test_corpus_self_consistency.py`, parametrized over
      `{java, go, python}`: for each language, run `tools/generate_gold.py`, assert the output is
      byte-identical to the committed `corpus/<language>/gold.sarif.json`, assert that file passes
      the SARIF v2.1.0 structural check (research.md #7 — closes `/speckit-analyze` finding D1),
      then run `tools/evaluate_scanner.py` with that file as both `--gold` and `--scanner` and
      assert `Precision == Recall == 1.0` with zero `False_Positives`/`False_Negatives` (FR-006,
      SC-001). Depends on: T007, T008. Expected to fail for all three languages until each
      language's phase below completes — that is the correct pre-corpus state.

**Checkpoint**: Foundation ready — tooling exists and is tested; user story phases may begin, in
strict Java → Go → Python order.

---

## Phase 3: User Story 1 - Java Vulnerability Corpus (Priority: P1) 🎯 MVP

**Goal**: A complete, self-consistent Java corpus covering every Java-applicable class from
`corpus/TAXONOMY.md` (20 classes), each with its required 2 vulnerable variants (3 only where
`TAXONOMY.md` flags `needs_3rd_variant: yes`) and a negative sample.

**Independent Test**: quickstart.md steps 1-5 scoped to `--language java`.

### Implementation for User Story 1

- [X] T010 [P] [US1] Author `corpus/java/cwe-079-cross-site-scripting/` — 2 vulnerable variants
      (3 only if `TAXONOMY.md` flags `needs_3rd_variant: yes`; unescaped user input written into
      an HTTP response/template) + 1 negative sample, GOLD markers per
      `contracts/marker-format.md`.
- [X] T011 [P] [US1] Author `corpus/java/cwe-089-sql-injection/` — string-concatenated SQL query
      built from unsanitized input, + negative sample using a parameterized query.
- [X] T012 [P] [US1] Author `corpus/java/cwe-078-os-command-injection/` — user input passed
      unsanitized into `Runtime.exec`/`ProcessBuilder`, + negative sample using a fixed argument
      list.
- [X] T013 [P] [US1] Author `corpus/java/cwe-020-improper-input-validation/` — user-controlled
      size value used unchecked as an array-allocation size, + validated negative sample.
- [X] T014 [P] [US1] Author `corpus/java/cwe-022-path-traversal/` — user-controlled filename
      concatenated into a file path with no normalization/allowlist, + negative sample that
      canonicalizes and checks the path.
- [X] T015 [P] [US1] Author `corpus/java/cwe-352-csrf/` — state-changing endpoint with no
      anti-CSRF token check, + negative sample that validates a token.
- [X] T016 [P] [US1] Author `corpus/java/cwe-434-unrestricted-file-upload/` — upload handler
      accepting any extension/content-type, + negative sample with an allowlist check.
- [X] T017 [P] [US1] Author `corpus/java/cwe-862-missing-authorization/` — sensitive action
      handler with no permission check, + negative sample with a role check.
- [X] T018 [P] [US1] Author `corpus/java/cwe-476-null-pointer-dereference/` — object used without
      a null check after a call that can return null, + negative sample with the check present.
- [X] T019 [P] [US1] Author `corpus/java/cwe-287-improper-authentication/` — login check that can
      be bypassed (e.g. non-constant-time or short-circuiting comparison), + negative sample.
- [X] T020 [P] [US1] Author `corpus/java/cwe-190-integer-overflow/` — user-controlled value
      multiplied into a fixed-width `int` used as a size with no overflow check, + negative
      sample using a checked/widened computation.
- [X] T021 [P] [US1] Author `corpus/java/cwe-502-deserialization-of-untrusted-data/` — untrusted
      bytes passed to `ObjectInputStream.readObject`, + negative sample using a safe/validated
      format.
- [X] T022 [P] [US1] Author `corpus/java/cwe-798-hardcoded-credentials/` — an obviously-placeholder
      but syntactically real-looking hardcoded password/secret constant used for auth, + negative
      sample reading it from external config.
- [X] T023 [P] [US1] Author `corpus/java/cwe-918-ssrf/` — server-side fetch of a user-supplied URL
      with no host allowlist, + negative sample with allowlist validation.
- [X] T024 [P] [US1] Author `corpus/java/cwe-306-missing-authentication-critical-function/` — a
      sensitive-operation handler with no authentication check at all, + negative sample.
- [X] T025 [P] [US1] Author `corpus/java/cwe-362-race-condition/` — check-then-act on a shared
      mutable field with no synchronization, + negative sample using proper locking.
- [X] T026 [P] [US1] Author `corpus/java/cwe-269-improper-privilege-management/` — privilege drop
      performed in the wrong order (or not verified), + negative sample with correct ordering.
- [X] T027 [P] [US1] Author `corpus/java/cwe-094-code-injection/` — untrusted input passed into a
      script-engine `eval`, + negative sample with no dynamic evaluation.
- [X] T028 [P] [US1] Author `corpus/java/cwe-863-incorrect-authorization/` — authorization check
      that verifies existence but not ownership of a resource, + negative sample checking
      ownership.
- [X] T029 [P] [US1] Author `corpus/java/cwe-276-incorrect-default-permissions/` — a created file
      given an overly permissive mode, + negative sample using a restrictive mode.
- [X] T030 [US1] Run `python tools/generate_gold.py --language java` to produce
      `corpus/java/gold.sarif.json`. Depends on: T010-T029, T008.
- [X] T031 [US1] Create `tests/fixtures/java_over_flagging_scanner.sarif.json` — a SARIF file that
      flags every Java sample, including negatives — for the SC-006 check. Depends on: T030.
- [X] T032 [US1] Make the `java` case of `tests/contract/test_corpus_self_consistency.py` (T009)
      pass, complete quickstart.md steps 1-5 scoped to `java` (all 6 success criteria — SC-001,
      SC-002, SC-005, SC-006 — not just SC-001/SC-006; closes `/speckit-analyze` finding F1), and
      append `java: complete (<today's date>)` to `corpus/STATUS.md`. Depends on: T030, T031, T009.
      Note: step 5 (SC-005) was validated against the over-flagging fixture as a generic,
      externally-authored SARIF input at the time; subsequently validated against real
      scanners (Semgrep, Bandit, gosec) — see docs/SCANNER_COMPARISON.md.

**Checkpoint**: Java corpus is complete, self-consistent, and independently testable (MVP
delivered). Go phase may now begin.

---

## Phase 4: User Story 2 - Go Vulnerability Corpus (Priority: P2)

**Goal**: A complete, self-consistent Go corpus covering the same 20 Go-applicable classes.

**Independent Test**: quickstart.md steps 1-5 scoped to `--language go`.

**Do not start before**: T032 (Java checkpoint) — per constitution Corpus Scope & Language
Rollout.

### Implementation for User Story 2

- [X] T033 [P] [US2] Author `corpus/go/cwe-079-cross-site-scripting/` — unescaped user input
      written via `text/template`/`fmt.Fprintf` into an HTTP response, + negative sample using
      `html/template`.
- [X] T034 [P] [US2] Author `corpus/go/cwe-089-sql-injection/` — string-concatenated SQL query, +
      negative sample using a parameterized query (`database/sql` placeholders).
- [X] T035 [P] [US2] Author `corpus/go/cwe-078-os-command-injection/` — user input passed
      unsanitized into `exec.Command("sh", "-c", ...)`, + negative sample using a fixed argument
      list.
- [X] T036 [P] [US2] Author `corpus/go/cwe-020-improper-input-validation/` — user-controlled size
      used unchecked as a slice-allocation size, + validated negative sample.
- [X] T037 [P] [US2] Author `corpus/go/cwe-022-path-traversal/` — user-controlled filename
      concatenated into a file path with no `filepath.Clean`/allowlist, + negative sample that
      does.
- [X] T038 [P] [US2] Author `corpus/go/cwe-352-csrf/` — state-changing handler with no anti-CSRF
      token check, + negative sample that validates one.
- [X] T039 [P] [US2] Author `corpus/go/cwe-434-unrestricted-file-upload/` — upload handler
      accepting any extension/content-type, + negative sample with an allowlist check.
- [X] T040 [P] [US2] Author `corpus/go/cwe-862-missing-authorization/` — sensitive handler with no
      permission check, + negative sample with a role check.
- [X] T041 [P] [US2] Author `corpus/go/cwe-476-null-pointer-dereference/` — pointer dereferenced
      without a nil check after a call that can return nil, + negative sample with the check.
- [X] T042 [P] [US2] Author `corpus/go/cwe-287-improper-authentication/` — login check that can be
      bypassed, + negative sample.
- [X] T043 [P] [US2] Author `corpus/go/cwe-190-integer-overflow/` — user-controlled value
      multiplied into a fixed-width `int` used as a size with no overflow check, + negative
      sample.
- [X] T044 [P] [US2] Author `corpus/go/cwe-502-deserialization-of-untrusted-data/` — untrusted
      bytes passed to `gob.Decode` with attacker-influenced type registration, + negative sample
      using a validated/safe format.
- [X] T045 [P] [US2] Author `corpus/go/cwe-798-hardcoded-credentials/` — obviously-placeholder but
      syntactically real-looking hardcoded secret constant, + negative sample reading it from
      config.
- [X] T046 [P] [US2] Author `corpus/go/cwe-918-ssrf/` — server-side `http.Get` of a user-supplied
      URL with no host allowlist, + negative sample with allowlist validation.
- [X] T047 [P] [US2] Author `corpus/go/cwe-306-missing-authentication-critical-function/` — a
      sensitive-operation handler with no authentication check, + negative sample.
- [X] T048 [P] [US2] Author `corpus/go/cwe-362-race-condition/` — goroutine-shared variable
      accessed without a mutex, + negative sample using `sync.Mutex`.
- [X] T049 [P] [US2] Author `corpus/go/cwe-269-improper-privilege-management/` — privilege drop in
      the wrong order (or unverified), + negative sample with correct ordering.
- [X] T050 [P] [US2] Author `corpus/go/cwe-094-code-injection/` — untrusted input rendered via a
      dynamically-parsed `text/template` string (template injection), + negative sample using a
      fixed template.
- [X] T051 [P] [US2] Author `corpus/go/cwe-863-incorrect-authorization/` — authorization check
      verifying existence but not ownership, + negative sample checking ownership.
- [X] T052 [P] [US2] Author `corpus/go/cwe-276-incorrect-default-permissions/` — a created file
      given an overly permissive `os.FileMode`, + negative sample using a restrictive mode.
- [X] T053 [US2] Run `python tools/generate_gold.py --language go` to produce
      `corpus/go/gold.sarif.json`. Depends on: T033-T052, T008.
- [X] T054 [US2] Create `tests/fixtures/go_over_flagging_scanner.sarif.json` for the SC-006 check.
      Depends on: T053.
- [X] T055 [US2] Make the `go` case of `tests/contract/test_corpus_self_consistency.py` pass,
      complete quickstart.md steps 1-5 scoped to `go`, and append `go: complete (<today's date>)`
      to `corpus/STATUS.md`. Depends on: T053, T054, T009.
      Note: step 5 (SC-005) validated against the over-flagging fixture as a generic,
      externally-authored SARIF input at the time; subsequently validated against real
      scanners (Semgrep, Bandit, gosec) — see docs/SCANNER_COMPARISON.md.

**Checkpoint**: Java and Go corpora both complete and independently testable. Python phase may
now begin.

---

## Phase 5: User Story 3 - Python Vulnerability Corpus (Priority: P3)

**Goal**: A complete, self-consistent Python corpus covering the 17 Python-applicable classes
(CWE-476, CWE-190, and CWE-362 are omitted per `corpus/TAXONOMY.md` — see T004).

**Independent Test**: quickstart.md steps 1-5 scoped to `--language python`.

**Do not start before**: T055 (Go checkpoint) — per constitution Corpus Scope & Language Rollout.

### Implementation for User Story 3

- [X] T056 [P] [US3] Author `corpus/python/cwe-079-cross-site-scripting/` — unescaped user input
      written into an HTTP response (e.g. Flask `Response` without autoescaping), + negative
      sample using Jinja2 autoescaping.
- [X] T057 [P] [US3] Author `corpus/python/cwe-089-sql-injection/` — an f-string/`%`-formatted SQL
      query built from unsanitized input, + negative sample using a parameterized query.
- [X] T058 [P] [US3] Author `corpus/python/cwe-078-os-command-injection/` — user input passed to
      `os.system`/`subprocess` with `shell=True`, + negative sample using an argument list with
      `shell=False`.
- [X] T059 [P] [US3] Author `corpus/python/cwe-020-improper-input-validation/` — user-controlled
      size used unchecked to pre-allocate a list/buffer, + validated negative sample.
- [X] T060 [P] [US3] Author `corpus/python/cwe-022-path-traversal/` — user-controlled filename
      concatenated into a path with no normalization/allowlist, + negative sample that checks it.
- [X] T061 [P] [US3] Author `corpus/python/cwe-352-csrf/` — state-changing view with no anti-CSRF
      token check, + negative sample that validates one.
- [X] T062 [P] [US3] Author `corpus/python/cwe-434-unrestricted-file-upload/` — upload handler
      accepting any extension/content-type, + negative sample with an allowlist check.
- [X] T063 [P] [US3] Author `corpus/python/cwe-862-missing-authorization/` — sensitive view with
      no permission check, + negative sample with a role check.
- [X] T064 [P] [US3] Author `corpus/python/cwe-287-improper-authentication/` — login check that
      can be bypassed (e.g. `==` on a secret instead of constant-time compare), + negative sample
      using `hmac.compare_digest`.
- [X] T065 [P] [US3] Author `corpus/python/cwe-502-deserialization-of-untrusted-data/` — untrusted
      bytes passed to `pickle.loads`, + negative sample using a safe format (e.g. `json.loads`).
- [X] T066 [P] [US3] Author `corpus/python/cwe-798-hardcoded-credentials/` — obviously-placeholder
      but syntactically real-looking hardcoded secret constant, + negative sample reading it from
      environment/config.
- [X] T067 [P] [US3] Author `corpus/python/cwe-918-ssrf/` — server-side `requests.get` of a
      user-supplied URL with no host allowlist, + negative sample with allowlist validation.
- [X] T068 [P] [US3] Author `corpus/python/cwe-306-missing-authentication-critical-function/` — a
      sensitive-operation view with no authentication check, + negative sample.
- [X] T069 [P] [US3] Author `corpus/python/cwe-269-improper-privilege-management/` — privilege
      drop in the wrong order (or unverified), + negative sample with correct ordering.
- [X] T070 [P] [US3] Author `corpus/python/cwe-094-code-injection/` — untrusted input passed to
      `eval`/`exec`, + negative sample with no dynamic evaluation.
- [X] T071 [P] [US3] Author `corpus/python/cwe-863-incorrect-authorization/` — authorization check
      verifying existence but not ownership, + negative sample checking ownership.
- [X] T072 [P] [US3] Author `corpus/python/cwe-276-incorrect-default-permissions/` — a file created
      with an overly permissive `os.chmod` mode, + negative sample using a restrictive mode.
- [X] T073 [US3] Run `python tools/generate_gold.py --language python` to produce
      `corpus/python/gold.sarif.json`. Depends on: T056-T072, T008.
- [X] T074 [US3] Create `tests/fixtures/python_over_flagging_scanner.sarif.json` for the SC-006
      check (this is the fixture already referenced by name in quickstart.md step 3). Depends on:
      T073.
- [X] T075 [US3] Make the `python` case of `tests/contract/test_corpus_self_consistency.py` pass,
      complete quickstart.md steps 1-5 scoped to `python`, and append
      `python: complete (<today's date>)` to `corpus/STATUS.md`. Depends on: T073, T074, T009.
      Note: step 5 (SC-005) validated against the over-flagging fixture as a generic,
      externally-authored SARIF input at the time; subsequently validated against real
      scanners (Semgrep, Bandit, gosec) — see docs/SCANNER_COMPARISON.md.

**Checkpoint**: All three language corpora complete, self-consistent, and independently testable.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T076 [P] Write `corpus/README.md` documenting the corpus's purpose, the layout contract
      (`contracts/corpus-layout.md`), and a pointer to quickstart.md for validation.
- [X] T077 [P] Add a CI workflow that runs `pytest` (T005, T006, T009) on every push, per the
      constitution's CLI-first/CI-native principle and plan.md's Target Platform.
- [X] T078 Run quickstart.md end-to-end for all three completed languages as a final combined
      validation pass. Depends on: T032, T055, T075.
- [X] T079 [P] Audit every sample across `corpus/java/`, `corpus/go/`, and `corpus/python/`
      against the constitution's Data & Artifact Standards (no real credentials, no
      actually-exploitable network-reachable target) — SC-004. Depends on: T032, T055, T075.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately.
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories.
- **User Stories (Phase 3-5)**: Depend on Foundational completion, **and on each other in strict
  order** (Java → Go → Python) per the constitution's Corpus Scope & Language Rollout principle —
  this feature does *not* follow the usual "stories can proceed in parallel" default.
- **Polish (Phase 6)**: Depends on all three user-story phases being complete.

### Within Each User Story

- Foundational tools (T007, T008) must exist before that story's `generate_gold.py`/self-consistency
  tasks run — already guaranteed by Phase 2 ordering.
- Class-authoring tasks within a story are independent of each other (different directories) and
  fully parallelizable.
- The `generate_gold.py` run, fixture creation, and self-consistency pass within a story are
  strictly sequential and depend on that story's class-authoring tasks being complete.

### Parallel Opportunities

- T002 and T003 (Setup) can run in parallel.
- T005 and T006 (Foundational tests) can run in parallel.
- All 20 class-authoring tasks within Phase 3 (T010-T029) can run in parallel.
- All 20 class-authoring tasks within Phase 4 (T033-T052) can run in parallel — but only after
  the Phase 3 checkpoint (T032).
- All 17 class-authoring tasks within Phase 5 (T056-T072) can run in parallel — but only after
  the Phase 4 checkpoint (T055).
- T076, T077, T079 (Polish) can run in parallel with each other.

---

## Parallel Example: User Story 1 (Java)

```bash
# Launch several class-authoring tasks for User Story 1 together (different directories):
Task: "Author corpus/java/cwe-079-cross-site-scripting/ per contracts/marker-format.md"
Task: "Author corpus/java/cwe-089-sql-injection/ per contracts/marker-format.md"
Task: "Author corpus/java/cwe-078-os-command-injection/ per contracts/marker-format.md"
Task: "Author corpus/java/cwe-022-path-traversal/ per contracts/marker-format.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories).
3. Complete Phase 3: Java corpus.
4. **STOP and VALIDATE**: run quickstart.md scoped to `java`; confirm the self-consistency
   contract test passes for `java`.
5. This is a usable MVP: any Java-capable scanner can already be benchmarked.

### Incremental Delivery

1. Setup + Foundational → tooling ready, tested, nothing to score yet.
2. Java corpus (US1) → validate independently → MVP.
3. Go corpus (US2), only after Java's checkpoint → validate independently.
4. Python corpus (US3), only after Go's checkpoint → validate independently.
5. Polish once all three are done.

### Note on team parallelism

Because this feature's language phases are constitutionally sequential (not the usual
independent-stories default), assigning different people to Java/Go/Python simultaneously would
violate the rollout rule. Parallelism within this feature is at the *class* level (many people can
author different Java classes at once), not the *language* level.

---

## Notes

- [P] tasks = different files, no dependencies within the same phase.
- [Story] label maps each task to its user story for traceability.
- Unlike most spec-kit features, story phases here are sequential by design — see the rollout
  override at the top of this document.
- Verify T005/T006 tests fail before implementing T007/T008 (Red-Green-Refactor, Principle IV).
- Commit after each class-authoring task or logical group.
- Stop at each phase checkpoint to validate that language's corpus independently before starting
  the next language.
