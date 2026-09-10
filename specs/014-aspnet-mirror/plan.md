# Implementation Plan: ASP.NET Core Companion Mirror

**Feature**: `specs/014-aspnet-mirror/spec.md`
**Status**: Ready

## 1. Execution Stages

1. **Stage 1: Tooling Support**: Add `csharp-aspnet` to `tools/generate_gold.py`'s `--language`
   choices. No other change needed — file/marker discovery is extension- and language-agnostic
   (`group.rglob("*")` plus a `GOLD:`/`SOURCE:` text search), verified by inspecting the generator
   before starting.
2. **Stage 2: Author `corpus/csharp-aspnet/`**: 10 CWE class directories, each built by wrapping
   the matching `corpus/csharp/cwe-*/` idiom (Feature 013) in an `[ApiController]` action, per
   `data-model.md`. Dispatched as 10 independent per-class units of work (one class's files never
   reference another's) — a template-application task, not a design task, since the idiom, the
   wrapper convention, and the file list are already fixed by this plan.
3. **Stage 3: Generate & verify gold**: Run `python tools/generate_gold.py --language
   csharp-aspnet`, confirm 32 findings across 10 classes, confirm self-consistency (Precision =
   Recall = 1.0 scoring the gold file against itself), confirm
   `tests/contract/test_depth_sink_discipline.py` passes against the new interprocedural samples.
4. **Stage 4: Contract test**: Add a `csharp-aspnet` entry to `FRAMEWORK_MIRRORS` in
   `tests/contract/test_framework_mirrors.py` (`classes=10`, `findings=32`,
   `required_annotation="[ApiController]"`, `sha256=` the generated gold file's digest).
5. **Stage 5: Repo-wide refresh**: `corpus/STATUS.md` (append-only), `corpus/README.md`,
   `docs/CORPUS.md`, `README.md`, `CLAUDE.md` (mirror count 4 → 5). `.github/workflows/ci.yml`'s
   deterministic-gold matrix only covers the 9 core languages, not mirrors (verified — mirrors are
   exercised solely through `pytest`), so it needs no change. `corpus/TAXONOMY.md` documents core
   per-language CWE coverage, not mirrors, and has no mirror section to update (verified by
   inspection of the existing 4-mirror precedent).

## 2. Delegation

Stage 2's 10 class directories are independent, well-specified (idiom, wrapper, file list, and
marker rules are all fixed in `data-model.md` before any class is written), and mechanical —
applying one fixed pattern ten times rather than making ten separate design decisions. Dispatched
to Haiku subagents in parallel, one per class; Stages 1, 3, 4, and 5 (tooling, verification,
contract-test registration, doc refresh) require judgment or cross-cutting repo knowledge and stay
with the orchestrating session.
