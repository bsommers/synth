# Implementation Plan: Framework-Annotated Corpus Mirrors

**Feature**: `specs/010-framework-mirrors/spec.md`  
**Status**: Ready  

## 1. Execution Stages

1. **Stage 1: Tooling Support**: Update `tools/generate_gold.py` to recognize mirror language identifiers (`python-flask`, `javascript-express`, `java-spring`, `go-gin`).
2. **Stage 2: Python Flask Mirror (`corpus/python-flask/`)**: Author 10 web/flow classes with `@app.route` handlers, generate deterministic `gold.sarif.json`.
3. **Stage 3: JavaScript Express Mirror (`corpus/javascript-express/`)**: Author 10 web/flow classes with Express route handlers, generate deterministic `gold.sarif.json`.
4. **Stage 4: Java Spring Boot Mirror (`corpus/java-spring/`)**: Author 10 web/flow classes with `@RestController`/`@GetMapping` handlers, generate deterministic `gold.sarif.json`.
5. **Stage 5: Go Gin Mirror (`corpus/go-gin/`)**: Author 10 web/flow classes with Gin engine handlers, generate deterministic `gold.sarif.json`.
6. **Stage 6: Contract Tests & CI**: Create `tests/contract/test_framework_mirrors.py`, pin SARIF hashes in `tests/contract/test_gold_files_unchanged.py`, update `.github/workflows/ci.yml`.
