### Task 10: Blinding Metadata Separation & Expanded Marker Stripping in `tools/export_blinded.py` (#78, #79)

**Files:**
- Modify: `tools/export_blinded.py` (lines ~23-45, ~135-155)
- Test: `tests/unit/test_export_blinded.py`

**Background:**
Currently `tools/export_blinded.py` writes the manifest and blinded gold SARIF into the same `output_dir` as the blinded source code. For strict LLM evaluation setups, metadata must be stored separately so the LLM agent cannot access the blinded gold answers. Additionally, `MARKER_LINE_RE` only strips Python/JS single-line comment markers (`//`, `#`), missing block comments (`/* GOLD: ... */`), 4–5 digit CWEs, and various annotation formats.

**Requirements:**
1. Write tests in `tests/unit/test_export_blinded.py`:
   - `test_metadata_written_to_separate_dir`: pass `metadata_dir` param → manifest and blinded gold SARIF written there, NOT in output_dir
   - `test_block_comment_marker_stripped`: source with `/* GOLD: CWE-089 */` → stripped to blank line after export
   - `test_four_digit_cwe_marker_stripped`: source with `# GOLD: CWE-1236` → stripped
2. Add `--metadata-dir` CLI option to `export_blinded_corpus()` function (default: same as `output_dir` for backwards compatibility):
   ```python
   def export_blinded_corpus(..., metadata_dir: Optional[str] = None, ...):
       meta_path = Path(metadata_dir).resolve() if metadata_dir else out_path
   ```
3. Update `MARKER_LINE_RE` to handle block comments and 3-5 digit CWEs:
   ```python
   MARKER_LINE_RE = re.compile(
       r"^\s*(?://|#|/\*)\s*(?:GOLD|SOURCE|GOLD_SOURCE):\s*CWE-\d{3,5}.*?(?:\*/)?$"
   )
   ```
4. Run `pytest tests/unit/test_export_blinded.py -q` and verify all pass.
5. Run `pytest tests/ -q` to verify nothing broke.
6. Commit: `fix(export-blinded): isolate metadata directory and expand marker stripping regex (#78, #79)`

**IMPORTANT — Constraints:**
- `tools/` must use Python standard library only
- `metadata_dir` default MUST be `None` (falls back to `output_dir`) for backward compatibility

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-10-report.md`
