# Implementation Tasks: ASP.NET Core Companion Mirror

**Feature**: `specs/014-aspnet-mirror/spec.md`
**Status**: Complete

## Task List

- [x] **T001**: Add `csharp-aspnet` to `tools/generate_gold.py`'s `--language` choices.
- [x] **T002**: Author `corpus/csharp-aspnet/cwe-020-improper-input-validation/`.
- [x] **T003**: Author `corpus/csharp-aspnet/cwe-022-path-traversal/`.
- [x] **T004**: Author `corpus/csharp-aspnet/cwe-078-os-command-injection/` (3rd variant).
- [x] **T005**: Author `corpus/csharp-aspnet/cwe-079-cross-site-scripting/` (3rd variant).
- [x] **T006**: Author `corpus/csharp-aspnet/cwe-089-sql-injection/` (3rd variant).
- [x] **T007**: Author `corpus/csharp-aspnet/cwe-094-code-injection/`.
- [x] **T008**: Author `corpus/csharp-aspnet/cwe-352-csrf/` (no interproc pair).
- [x] **T009**: Author `corpus/csharp-aspnet/cwe-434-unrestricted-file-upload/`.
- [x] **T010**: Author `corpus/csharp-aspnet/cwe-502-deserialization-of-untrusted-data/`.
- [x] **T011**: Author `corpus/csharp-aspnet/cwe-918-ssrf/`.
- [x] **T012**: Generate and verify `corpus/csharp-aspnet/gold.sarif.json` (32 findings, self-consistent, depth-sink discipline clean).
- [x] **T013**: Add `csharp-aspnet` to `tests/contract/test_framework_mirrors.py`'s `FRAMEWORK_MIRRORS`.
- [x] **T014**: Update `corpus/STATUS.md`, `corpus/README.md`, `docs/CORPUS.md`, `README.md`, `CLAUDE.md`, `docs/ROADMAP.md`.
- [x] **T015**: Full test suite green; commit.
