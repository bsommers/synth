# Task 12 Implementation Report: Fix Secondary Flaws in Timing-Safe Sanitizers & Upload Negatives (#64, #65)

- **Status**: DONE
- **Commit SHA**: `d00533dffcda0a9228c077912aaa882b0fb389d5`

## Changes Summary

1. **Eliminated Secondary Command Injection in Timing-Safe Sanitizers (#64)**:
   - Modified `corpus/sanitizers/python/crypto_verification.py`, `corpus/sanitizers/javascript/crypto_verification.js`, `corpus/sanitizers/go/crypto_verification.go`, and `corpus/sanitizers/java/CryptoVerification.java`.
   - Replaced caller-controlled shell command execution (`action_cmd`) with an allowlist lookup table (`ALLOWED_ACTIONS`) mapping permitted actions to safe commands (`uptime`, `ping`), preserving dangerous sink operations while ensuring untrusted parameters never reach shell sinks.

2. **Eliminated Path Traversal in CWE-434 Negative Upload Samples (#65)**:
   - Updated `negative_1.*` across languages using raw path concatenation (`upload_dir + "/" + filename`):
     - `corpus/python/cwe-434-unrestricted-file-upload/negative_1.py`: `uuid.uuid4()` with original extension via `os.path.join`.
     - `corpus/go/cwe-434-unrestricted-file-upload/negative_1.go`: `crypto/rand` hex string with original extension via `filepath.Join`.
     - `corpus/java/cwe-434-unrestricted-file-upload/negative_1.java`: `UUID.randomUUID()` with original extension via `new File(uploadDir, safeName)`.
     - `corpus/c/cwe-434-unrestricted-file-upload/negative_1.c`: Random hex filename preserving checked extension.
     - `corpus/cpp/cwe-434-unrestricted-file-upload/negative_1.cpp`: Unpredictable random hex filename preserving checked extension.
     - `corpus/rust/cwe-434-unrestricted-file-upload/negative_1.rs`: `SystemTime` nanoseconds hex filename preserving checked extension.
     - `corpus/typescript/cwe-434-unrestricted-file-upload/negative_1.ts`: Stdlib `crypto.randomUUID()` filename preserving extension.
     - `corpus/zig/cwe-434-unrestricted-file-upload/negative_1.zig`: `std.time.nanoTimestamp()` hex filename preserving extension.
   - Preserved already-safe implementations across frameworks/languages (`python-flask`, `javascript`, `javascript-express`, `go-gin`, `java-spring`, `csharp`, `csharp-aspnet`, `php`).

3. **Invariants Preserved**:
   - Zero modifications to `gold.sarif.json` files or `tools/generate_gold.py`.
   - Contract test `test_gold_files_unchanged.py` passes 16/16.

## Verification Commands & Outputs

```
$ pytest tests/contract/test_sanitizer_matrix.py tests/contract/test_python_path_sanitized_discipline.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 41 items

tests/contract/test_sanitizer_matrix.py::test_sanitizer_samples_count_and_coverage PASSED [  2%]
tests/contract/test_sanitizer_matrix.py::test_sanitizer_samples_have_no_gold_markers PASSED [  4%]
tests/contract/test_sanitizer_matrix.py::test_sanitizer_samples_retain_dangerous_sinks PASSED [  7%]
tests/contract/test_sanitizer_matrix.py::test_over_flagging_scanner_penalized PASSED [  9%]
tests/contract/test_sanitizer_matrix.py::test_sanitizer_aware_scanner_rewarded PASSED [ 12%]
tests/contract/test_sanitizer_matrix.py::test_relative_scanner_uris_penalized PASSED [ 14%]
tests/contract/test_python_path_sanitized_discipline.py::test_every_flow_bearing_class_has_a_path_sanitized_negative PASSED [ 17%]
tests/contract/test_python_path_sanitized_discipline.py::test_path_sanitized_negatives_have_no_gold_finding PASSED [ 19%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-020-improper-input-validation] PASSED [ 21%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-022-path-traversal] PASSED [ 24%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-078-os-command-injection] PASSED [ 26%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-079-cross-site-scripting] PASSED [ 29%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-089-sql-injection] PASSED [ 31%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-094-code-injection] PASSED [ 34%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-434-unrestricted-file-upload] PASSED [ 36%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-502-deserialization-of-untrusted-data] PASSED [ 39%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_still_crosses_a_function_boundary[cwe-918-ssrf] PASSED [ 41%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-020-improper-input-validation] PASSED [ 43%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-022-path-traversal] PASSED [ 46%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-078-os-command-injection] PASSED [ 48%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-079-cross-site-scripting] PASSED [ 51%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-089-sql-injection] PASSED [ 53%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-094-code-injection] PASSED [ 56%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-434-unrestricted-file-upload] PASSED [ 58%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-502-deserialization-of-untrusted-data] PASSED [ 60%]
tests/contract/test_python_path_sanitized_discipline.py::test_sanitizer_is_not_in_the_sinks_function[cwe-918-ssrf] PASSED [ 63%]
tests/contract/test_python_path_sanitized_discipline.py::test_flow_over_flagging_produces_attributable_false_positives PASSED [ 65%]
tests/contract/test_python_path_sanitized_discipline.py::test_sink_only_scanner_is_separated_only_by_precision PASSED [ 68%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-020-improper-input-validation] PASSED [ 70%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[vuln_crossfile_1_0] PASSED [ 73%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-022-path-traversal] PASSED [ 75%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[vuln_crossfile_1_1] PASSED [ 78%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-078-os-command-injection] PASSED [ 80%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[vuln_crossfile_1_2] PASSED [ 82%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-079-cross-site-scripting] PASSED [ 85%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[vuln_crossfile_1_3] PASSED [ 87%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-089-sql-injection] PASSED [ 90%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-094-code-injection] PASSED [ 92%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-434-unrestricted-file-upload] PASSED [ 95%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-502-deserialization-of-untrusted-data] PASSED [ 97%]
tests/contract/test_python_path_sanitized_discipline.py::test_depth_sample_sink_receives_rather_than_builds[cwe-918-ssrf] PASSED [100%]

============================== 41 passed in 0.05s ==============================

$ pytest tests/ -q
........................................................................ [ 14%]
........................................................................ [ 28%]
........................................................................ [ 42%]
........................................................................ [ 56%]
........................................................................ [ 70%]
........................................................................ [ 84%]
........................................................................ [ 98%]
..........                                                               [100%]
514 passed in 4.44s
```
