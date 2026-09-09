# Implementation Tasks: Framework-Annotated Corpus Mirrors

**Feature**: `specs/010-framework-mirrors/spec.md`  
**Status**: Complete  

## Task List

- [x] **T001**: Update `tools/generate_gold.py` to support framework mirror languages (`python-flask`, `javascript-express`, `java-spring`, `go-gin`).
- [x] **T002**: Author `corpus/python-flask/` across 10 web classes (32 gold findings) and generate `corpus/python-flask/gold.sarif.json`.
- [x] **T003**: Author `corpus/javascript-express/` across 10 web classes (32 gold findings) and generate `corpus/javascript-express/gold.sarif.json`.
- [x] **T004**: Author `corpus/java-spring/` across 10 web classes (32 gold findings) and generate `corpus/java-spring/gold.sarif.json`.
- [x] **T005**: Author `corpus/go-gin/` across 10 web classes (32 gold findings) and generate `corpus/go-gin/gold.sarif.json`.
- [x] **T006**: Add `tests/contract/test_framework_mirrors.py` verifying all 4 mirrors, framework decorators, and self-consistency.
- [x] **T007**: Update `tests/contract/test_gold_files_unchanged.py`, `.github/workflows/ci.yml`, and `corpus/STATUS.md`.
