# Task 4 Implementation Report: Parse Hexadecimal Address Offsets without ValueError (#57)

- **Status**: DONE
- **Commit SHA**: `556d2bf5cfd56bddcd98ca260119219b29117054`

## Changes Summary

1. **Safe Base-0 Line Number / Address Offset Parsing (#57)**:
   - Added `parse_line_number(raw_line: Any, default: int = 1) -> int` to `tools/adapt_binary_sast.py`.
   - Utilizes `int(str(raw_line), 0)` to automatically parse base-10 integers, hexadecimal offsets (e.g. `"0x4010a0"`, `"0X00401122"`), and safe fallback defaulting to 1 on `ValueError` or `TypeError`.
   - Updated `adapt_ghidra_findings`, `adapt_angr_findings`, and `adapt_binja_findings` to use `parse_line_number` across `line`, `line_number`, `hlil_line`, `source_line`, and `address_offset` fields.

2. **Unit Tests**:
   - Added `test_adapt_binja_json` covering basic Binary Ninja HLIL tag adaptation.
   - Added parameterized `test_adapt_hex_address_offsets` verifying hex strings (`"0x4010a0"`, `"0X00401122"`, `"0x0"`) parse cleanly into correct line integers across Ghidra, angr, and Binja adapters.
   - Added parameterized `test_adapt_invalid_line_offsets` verifying invalid strings (`"invalid"`, `""`, `"0xZZZ"`, `None`, `"not_a_hex"`) default to line 1 without raising `ValueError`.

## Verification Commands & Outputs

```
$ pytest tests/unit/test_adapt_binary_sast.py -v
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0 -- /usr/bin/python3
rootdir: /home/bill/src/synth
configfile: pyproject.toml
plugins: anyio-4.14.2, typeguard-4.4.4
collecting ... collected 11 items

tests/unit/test_adapt_binary_sast.py::test_normalize_cwe PASSED          [  9%]
tests/unit/test_adapt_binary_sast.py::test_adapt_ghidra_json PASSED      [ 18%]
tests/unit/test_adapt_binary_sast.py::test_adapt_angr_json PASSED        [ 27%]
tests/unit/test_adapt_binary_sast.py::test_adapt_cli_execution PASSED    [ 36%]
tests/unit/test_adapt_binary_sast.py::test_adapt_binja_json PASSED       [ 45%]
tests/unit/test_adapt_binary_sast.py::test_adapt_hex_address_offsets[ghidra] PASSED [ 54%]
tests/unit/test_adapt_binary_sast.py::test_adapt_hex_address_offsets[angr] PASSED [ 63%]
tests/unit/test_adapt_binary_sast.py::test_adapt_hex_address_offsets[binja] PASSED [ 72%]
tests/unit/test_adapt_binary_sast.py::test_adapt_invalid_line_offsets[ghidra] PASSED [ 81%]
tests/unit/test_adapt_binary_sast.py::test_adapt_invalid_line_offsets[angr] PASSED [ 90%]
tests/unit/test_adapt_binary_sast.py::test_adapt_invalid_line_offsets[binja] PASSED [100%]

============================== 11 passed in 0.05s ==============================
```
