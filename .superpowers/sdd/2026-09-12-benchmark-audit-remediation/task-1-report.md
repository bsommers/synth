# Task 1 Implementation Report: CWD-Dependent Path Normalization and Dynamic CLI in `tools/generate_gold.py` (#52, #63)

- **Status**: DONE
- **Commit SHA**: `dfe862f0231f0a4e99e191a812de3cde002120f1`

## Changes Summary

1. **Anchored URI Generation to Repo Root (#52)**:
   - Defined `REPO_ROOT = Path(__file__).resolve().parent.parent` in `tools/generate_gold.py`.
   - Updated `_uri_for(path: Path)` to resolve relative to `REPO_ROOT`, falling back to `Path.cwd()` and `str(path)`, standardizing separators with `.replace("\\", "/")`.
   - Eliminates directory-dependent path variations when generating SARIF from subdirectories or external working directories.

2. **Dynamic CLI Language Discovery (#63)**:
   - Added `discover_languages(corpus_dir: Optional[Path] = None)` to dynamically list directories in `corpus/` excluding `sanitizers` and dotfiles.
   - Added `build_parser()` using dynamically discovered choices.
   - Refactored `main(argv: Optional[list] = None)` to use `build_parser()`.

3. **Regression Tests**:
   - `test_generate_gold_from_nested_cwd`: verifies generator run under a nested/foreign CWD emits relative URIs anchored to repo root without leading `/` or Windows drive letters.
   - `test_cli_language_discovery`: verifies dynamic discovery matches directory listing excluding `sanitizers`, and parser accepts discovered options.

## Verification Commands & Outputs

```
$ pytest tests/unit/test_generate_gold.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 31 items

tests/unit/test_generate_gold.py::test_single_class_two_variants_and_negative PASSED [  3%]
tests/unit/test_generate_gold.py::test_marker_line_is_line_below_marker PASSED [  6%]
tests/unit/test_generate_gold.py::test_mismatched_cwe_id_fails PASSED    [  9%]
tests/unit/test_generate_gold.py::test_zero_markers_on_vulnerable_sample_fails PASSED [ 12%]
tests/unit/test_generate_gold.py::test_multiple_markers_on_vulnerable_sample_fails PASSED [ 16%]
tests/unit/test_generate_gold.py::test_negative_sample_with_marker_fails PASSED [ 19%]
tests/unit/test_generate_gold.py::test_non_contiguous_variant_index_fails PASSED [ 22%]
tests/unit/test_generate_gold.py::test_variant_count_must_be_two_by_default PASSED [ 25%]
tests/unit/test_generate_gold.py::test_variant_count_of_three_allowed_when_flagged PASSED [ 29%]
tests/unit/test_generate_gold.py::test_deterministic_rerun_is_byte_identical PASSED [ 32%]
tests/unit/test_generate_gold.py::test_sarif_structural_validation_required_fields_present PASSED [ 35%]
tests/unit/test_generate_gold.py::test_findings_sorted_by_uri_then_line_then_rule PASSED [ 38%]
tests/unit/test_generate_gold.py::test_interproc_file_is_collected_and_yields_a_finding PASSED [ 41%]
tests/unit/test_generate_gold.py::test_interproc_sample_does_not_count_toward_the_variant_requirement PASSED [ 45%]
tests/unit/test_generate_gold.py::test_interproc_negative_must_not_carry_a_marker PASSED [ 48%]
tests/unit/test_generate_gold.py::test_crossfile_group_yields_exactly_one_finding_at_the_sink PASSED [ 51%]
tests/unit/test_generate_gold.py::test_crossfile_group_with_two_markers_is_rejected PASSED [ 54%]
tests/unit/test_generate_gold.py::test_crossfile_group_with_one_file_is_rejected PASSED [ 58%]
tests/unit/test_generate_gold.py::test_negative_crossfile_group_with_a_marker_is_rejected PASSED [ 61%]
tests/unit/test_generate_gold.py::test_depth_sample_marker_class_must_match_its_directory PASSED [ 64%]
tests/unit/test_generate_gold.py::test_crossfile_group_ignores_build_artifacts PASSED [ 67%]
tests/unit/test_generate_gold.py::test_interproc_sample_requires_source_marker PASSED [ 70%]
tests/unit/test_generate_gold.py::test_interproc_sample_with_mismatched_source_cwe_is_rejected PASSED [ 74%]
tests/unit/test_generate_gold.py::test_interproc_sample_with_multiple_source_markers_is_rejected PASSED [ 77%]
tests/unit/test_generate_gold.py::test_single_function_sample_with_source_marker_is_rejected PASSED [ 80%]
tests/unit/test_generate_gold.py::test_negative_sample_with_source_marker_is_rejected PASSED [ 83%]
tests/unit/test_generate_gold.py::test_crossfile_group_requires_source_marker PASSED [ 87%]
tests/unit/test_generate_gold.py::test_crossfile_group_with_two_source_markers_is_rejected PASSED [ 90%]
tests/unit/test_generate_gold.py::test_depth_samples_emit_codeflows_in_sarif PASSED [ 93%]
tests/unit/test_generate_gold.py::test_generate_gold_from_nested_cwd PASSED [ 96%]
tests/unit/test_generate_gold.py::test_cli_language_discovery PASSED     [100%]

============================== 31 passed in 0.07s ==============================

$ pytest tests/contract/test_gold_files_unchanged.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 16 items

tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-csharp] PASSED [  6%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-go] PASSED [ 12%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-javascript] PASSED [ 18%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-python] PASSED [ 25%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[c] PASSED [ 31%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[cpp] PASSED [ 37%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[csharp] PASSED [ 43%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[go] PASSED [ 50%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[java] PASSED [ 56%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[javascript] PASSED [ 62%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[php] PASSED [ 68%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[python] PASSED [ 75%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[rust] PASSED [ 81%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[solidity] PASSED [ 87%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[typescript] PASSED [ 93%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[zig] PASSED [100%]

============================== 16 passed in 0.01s ==============================
```
