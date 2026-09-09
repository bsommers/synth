# Quickstart: JavaScript Synthetic Vulnerability Corpus

**Feature**: `specs/009-javascript-corpus/spec.md`  
**Status**: Complete  

## Steps

1. **Generate Gold SARIF for JavaScript**:
   ```bash
   python tools/generate_gold.py --language javascript
   ```
   *Expected output*: `{"language": "javascript", "gold_path": "corpus/javascript/gold.sarif.json", "classes_found": 17, "findings_written": 50}`

2. **Verify Self-Consistency**:
   ```bash
   python tools/evaluate_scanner.py \
     --gold corpus/javascript/gold.sarif.json \
     --scanner corpus/javascript/gold.sarif.json
   ```
   *Expected output*: `TP=50 FP=0 FN=0 Precision=1.0000 Recall=1.0000 F1=1.0000`

3. **Verify Depth Recall Partitioning**:
   ```bash
   python tools/recall_by_shape.py \
     --gold corpus/javascript/gold.sarif.json \
     --scanner corpus/javascript/gold.sarif.json
   ```

4. **Verify SARIF CodeFlows Flow Fidelity**:
   ```bash
   python tools/score_codeflows.py \
     --gold corpus/javascript/gold.sarif.json \
     --scanner corpus/javascript/gold.sarif.json
   ```
   *Expected output*: `eligible=13 flow_matched=13 flow_wrong_source=0 no_flow_reported=0`

5. **Run the Full Test Suite**:
   ```bash
   python -m pytest tests/ -v
   ```
