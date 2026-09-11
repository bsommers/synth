# Implementation Tasks: Asynchronous & Event-Loop Dataflow Depth Suite

**Feature**: `specs/019-async-event-loop-depth/spec.md`  
**Status**: In Progress  

## Task List

### Phase 1: Reference Guide & Specification
- [x] **T001**: Author comprehensive technical guide `docs/ASYNC_EVENT_LOOP_TAINT_TRACKING.md`.
- [x] **T002**: Author `specs/019-async-event-loop-depth/spec.md` and `specs/019-async-event-loop-depth/tasks.md`.

### Phase 2: Async Corpus Authoring Across 4 Ecosystems
- [ ] **T003**: Author Python `asyncio` depth samples (`asyncio.create_task`, `asyncio.gather`, `asyncio.Queue`, `async for`) in `corpus/async-python/` across flow classes (CWE-089, CWE-078, CWE-022, CWE-079).
- [ ] **T004**: Author TypeScript/JavaScript Promise depth samples (`Promise.all`, async generators, `EventEmitter`) in `corpus/async-javascript/` across flow classes.
- [ ] **T005**: Author Go Goroutine & Channel depth samples (`chan Job`, `select`, worker pools) in `corpus/async-go/` across flow classes.
- [ ] **T006**: Author C# Task & `IAsyncEnumerable<T>` depth samples (`Task.WhenAll`, async streams) in `corpus/async-csharp/` across flow classes.

### Phase 3: Gold Generation & Verification
- [ ] **T007**: Update `tools/generate_gold.py` to support `--language async-python`, `async-javascript`, `async-go`, `async-csharp`.
- [ ] **T008**: Generate `gold.sarif.json` for all four async corpora and verify 100% SARIF `codeFlows` flow fidelity with `tools/score_codeflows.py`.
- [ ] **T009**: Pin SHA-256 hashes in `tests/contract/test_gold_files_unchanged.py` and add self-consistency contract tests.
- [ ] **T10**: Update documentation, `README.md`, `corpus/STATUS.md`, and dashboard tooling.
