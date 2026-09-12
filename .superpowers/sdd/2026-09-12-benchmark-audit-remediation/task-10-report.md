# Task 10 Report: Blinding Metadata Separation & Expanded Marker Stripping (#78, #79)

- **Status**: DONE
- **Commit**: `be878ae02902ca2a8e1268bd1c7f4c3b1a8d6db5`
- **Files Modified**:
  - `tools/export_blinded.py`
  - `tests/unit/test_export_blinded.py`

## Implementation Summary
- Extended `MARKER_LINE_RE` in `tools/export_blinded.py` to match block comments (`/* ... */`) and 3-5 digit CWEs (`CWE-\d{3,5}`).
- Added optional `metadata_dir: Optional[str] = None` argument to `export_blinded_corpus()` (defaults to `output_dir` for backwards compatibility).
- Added `--metadata-dir` argument to CLI argument parser in `main()`.
- Directed `manifest.json` and `gold.blinded.sarif.json` output to `meta_path`.
- Added unit tests in `tests/unit/test_export_blinded.py`:
  - `test_metadata_written_to_separate_dir`: ensures manifest and blinded gold SARIF are saved strictly to `metadata_dir` and not in `output_dir`.
  - `test_block_comment_marker_stripped`: verifies `/* GOLD: CWE-089 */` is stripped to blank line.
  - `test_four_digit_cwe_marker_stripped`: verifies `# GOLD: CWE-1236` is stripped.

## Verification
- TDD cycle:
  - Initial tests failed with `TypeError` (`metadata_dir` unexpected keyword) and `AssertionError` (block comment marker not stripped).
  - Implemented fix in `tools/export_blinded.py`.
  - All 5 tests passed:
```
tests/unit/test_export_blinded.py::test_strip_markers_from_source_preserves_line_count PASSED [ 20%]
tests/unit/test_export_blinded.py::test_export_blinded_corpus_creates_workspace_and_manifest PASSED [ 40%]
tests/unit/test_export_blinded.py::test_metadata_written_to_separate_dir PASSED [ 60%]
tests/unit/test_export_blinded.py::test_block_comment_marker_stripped PASSED [ 80%]
tests/unit/test_export_blinded.py::test_four_digit_cwe_marker_stripped PASSED [100%]
5 passed in 0.02s
```
