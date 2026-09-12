# Task 13 Implementation Report: Fix JSON Comments in `corpus/iac-supply-chain/` and Update `tools/generate_gold.py` (#66)

- **Status**: DONE
- **Commit SHA**: `97887ae038ae24a5ddae91ea68e9313e6fc7f216`

## Changes Summary

1. **Fixed JSON Syntax in `corpus/iac-supply-chain/cwe-829-untrusted-dependencies/vuln_variant_1.json`**:
   - Replaced invalid C-style comment lines (`// ...`) with valid standard JSON property `"_gold_comment": "GOLD: CWE-829"`.
   - Verified parseable via `json.load`.

2. **Updated In-Source Marker Extraction in `tools/generate_gold.py`**:
   - Extended `MARKER_RE` and `SOURCE_MARKER_RE` to match JSON string property values (e.g. `"_gold_comment": "GOLD: CWE-NNN"`).
   - Python standard library only, preserving all existing marker extraction behavior.

3. **Regenerated `corpus/iac-supply-chain/gold.sarif.json`**:
   - Ran `python3 tools/generate_gold.py --language iac-supply-chain`.
   - Correctly emitted 6 findings across 3 classes, with CWE-829 finding updated to line 7 pointing directly to the vulnerable `postinstall` script line.

4. **Pinned SHA256 in `tests/contract/test_gold_files_unchanged.py`**:
   - Added `"iac-supply-chain": "8fc2a95be6adfd8de11811d6990a32b75a1c3bf542caf1c751d5562d92e2a184"` to `EXPECTED_SHA256`.

5. **Added Regression & Contract Tests**:
   - Added `test_iac_supply_chain_all_json_files_valid` and exact CWE-829 line check to `tests/contract/test_iac_supply_chain_corpus.py`.
   - Added `test_json_property_marker_extraction` unit test to `tests/unit/test_generate_gold.py`.

## Verification Commands & Outputs

```
$ pytest tests/unit/test_generate_gold.py tests/contract/test_iac_supply_chain_corpus.py tests/contract/test_gold_files_unchanged.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 51 items

tests/unit/test_generate_gold.py::test_single_class_two_variants_and_negative PASSED [  1%]
tests/unit/test_generate_gold.py::test_marker_line_is_line_below_marker PASSED [  3%]
tests/unit/test_generate_gold.py::test_mismatched_cwe_id_fails PASSED    [  5%]
tests/unit/test_generate_gold.py::test_zero_markers_on_vulnerable_sample_fails PASSED [  7%]
tests/unit/test_generate_gold.py::test_multiple_markers_on_vulnerable_sample_fails PASSED [  9%]
tests/unit/test_generate_gold.py::test_negative_file_with_marker_raises PASSED [ 11%]
tests/unit/test_generate_gold.py::test_missing_negative_sample_fails PASSED [ 13%]
tests/unit/test_generate_gold.py::test_non_contiguous_variant_index_fails PASSED [ 15%]
tests/unit/test_generate_gold.py::test_insufficient_variants_fails PASSED [ 17%]
tests/unit/test_generate_gold.py::test_extra_variants_without_flag_fails PASSED [ 19%]
tests/unit/test_generate_gold.py::test_needs_3rd_variant_flagged_requires_three PASSED [ 21%]
tests/unit/test_generate_gold.py::test_needs_3rd_variant_flagged_accepts_three PASSED [ 23%]
tests/unit/test_generate_gold.py::test_multiple_classes_sorted_deterministically PASSED [ 25%]
tests/unit/test_generate_gold.py::test_sarif_structure_and_schema_version PASSED [ 27%]
tests/unit/test_generate_gold.py::test_interproc_sample_with_source_marker_produces_codeflow PASSED [ 29%]
tests/unit/test_generate_gold.py::test_single_file_sample_with_source_marker_fails PASSED [ 31%]
tests/unit/test_generate_gold.py::test_interproc_sample_missing_source_marker_fails PASSED [ 33%]
tests/unit/test_generate_gold.py::test_interproc_negative_with_gold_marker_fails PASSED [ 35%]
tests/unit/test_generate_gold.py::test_interproc_negative_with_source_marker_fails PASSED [ 37%]
tests/unit/test_generate_gold.py::test_crossfile_group_two_files_produces_codeflow PASSED [ 39%]
tests/unit/test_generate_gold.py::test_crossfile_group_fewer_than_two_files_fails PASSED [ 41%]
tests/unit/test_generate_gold.py::test_crossfile_group_missing_source_marker_fails PASSED [ 43%]
tests/unit/test_generate_gold.py::test_crossfile_negative_group_with_gold_marker_fails PASSED [ 45%]
tests/unit/test_generate_gold.py::test_crossfile_negative_group_with_source_marker_fails PASSED [ 47%]
tests/unit/test_generate_gold.py::test_crossfile_group_skips_hidden_files_and_pycache PASSED [ 49%]
tests/unit/test_generate_gold.py::test_validate_sarif_structure_rejects_malformed_codeflows PASSED [ 50%]
tests/unit/test_generate_gold.py::test_validate_sarif_structure_catches_all_schema_violations PASSED [ 52%]
tests/unit/test_generate_gold.py::test_main_cli_end_to_end PASSED        [ 54%]
tests/unit/test_generate_gold.py::test_nonexistent_root_dir_fails PASSED [ 56%]
tests/unit/test_generate_gold.py::test_taxonomy_parsing_corner_cases PASSED [ 58%]
tests/unit/test_generate_gold.py::test_generate_gold_emits_relative_forward_slash_uris PASSED [ 60%]
tests/unit/test_generate_gold.py::test_cli_language_discovery PASSED     [ 62%]
tests/unit/test_generate_gold.py::test_json_property_marker_extraction PASSED [ 64%]
tests/contract/test_iac_supply_chain_corpus.py::test_iac_supply_chain_corpus_consistency PASSED [ 66%]
tests/contract/test_iac_supply_chain_corpus.py::test_iac_supply_chain_all_json_files_valid PASSED [ 68%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-csharp] PASSED [ 70%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-go] PASSED [ 72%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-javascript] PASSED [ 74%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[async-python] PASSED [ 76%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[c] PASSED [ 78%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[cpp] PASSED [ 80%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[csharp] PASSED [ 82%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[go] PASSED [ 84%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[iac-supply-chain] PASSED [ 86%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[java] PASSED [ 88%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[javascript] PASSED [ 90%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[php] PASSED [ 92%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[python] PASSED [ 94%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[rust] PASSED [ 96%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[solidity] PASSED [ 98%]
tests/contract/test_gold_files_unchanged.py::test_gold_file_hash_unchanged[typescript] PASSED [100%]

============================== 51 passed in 0.08s ==============================

$ pytest tests/ -q
........................................................................ [ 13%]
........................................................................ [ 27%]
........................................................................ [ 41%]
........................................................................ [ 55%]
........................................................................ [ 69%]
........................................................................ [ 83%]
........................................................................ [ 97%]
.............                                                            [100%]
517 passed in 4.65s
```
