# CLI Contract Addendum: `tools/generate_gold.py --language javascript`

**Feature**: `specs/009-javascript-corpus/spec.md`  
**Status**: Complete  

## Synopsis

```bash
python tools/generate_gold.py --language javascript
```

## Options

* `--language javascript`: Discovers JavaScript files in `corpus/javascript/`, parses `// GOLD:` and `// SOURCE:` markers, and writes `corpus/javascript/gold.sarif.json`.

## Supported Extensions

* `.js`
* `.mjs`
* `.cjs`

## Output Contract

Emits valid SARIF v2.1.0 JSON with `runs[0].tool.driver.name = "synth-gold-generator"`.
For flow-bearing depth samples, includes standard `codeFlows` / `threadFlows` objects linking the `SOURCE:` location to the `GOLD:` sink location.

Output JSON path: `corpus/javascript/gold.sarif.json`.
Findings count: exactly 50 findings.
