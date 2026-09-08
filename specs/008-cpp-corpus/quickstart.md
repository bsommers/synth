# Quickstart & Verification Guide: C++ Synthetic Vulnerability Corpus

**Feature**: `specs/008-cpp-corpus/spec.md`

## 1. Prerequisites
- Python 3.11+ virtual environment (`.venv`).
- Repository dependencies installed (`pytest`, `jsonschema`).

## 2. Generate C++ Gold SARIF
```bash
python tools/generate_gold.py --language cpp
```
Expected output:
```json
{"language": "cpp", "gold_path": "corpus/cpp/gold.sarif.json", "classes_found": 23, "findings_written": 65}
```

## 3. Verify Self-Consistency & 100% Precision / Recall
```bash
python tools/evaluate_scanner.py corpus/cpp/gold.sarif.json corpus/cpp/gold.sarif.json
```
Expected output:
- `Precision: 1.0`
- `Recall: 1.0`
- `True_Positives: 65`
- `False_Positives: 0`
- `False_Negatives: 0`

## 4. Verify Flow-Fidelity CodeFlows Scoring
```bash
python tools/score_codeflows.py --gold corpus/cpp/gold.sarif.json --scanner corpus/cpp/gold.sarif.json
```
Expected output:
- `eligible: 16` (12 interproc + 4 crossfile)
- `flow_matched: 16`
- `flow_wrong_source: 0`
- `no_flow_reported: 0`
- `flow_fidelity: 1.0`

## 5. Run Contract Tests
```bash
pytest tests/contract/test_corpus_self_consistency.py
pytest tests/contract/test_cpp_raii_discipline.py
pytest tests/contract/test_gold_files_unchanged.py
```
Expected: All tests pass 100% green.
