### Task 4: Fix Hex Address Offset Crash in `tools/adapt_binary_sast.py` (#57)

**Files:**
- Modify: `tools/adapt_binary_sast.py:33,57,81`
- Test: `tests/unit/test_adapt_binary_sast.py`

**Interfaces:**
- Consumes: Raw decompiler / binary SAST JSON alerts (Ghidra, angr, Binary Ninja).
- Produces: Normalized SARIF results with integer line numbers parsed from decimal or hex.

**Requirements:**
1. In `tools/adapt_binary_sast.py`:
   - Parse `line`, `line_number`, or `address_offset` using base-0 auto-detection (`int(str(raw_line), 0)`) wrapped in a safe `try/except (ValueError, TypeError)` block defaulting to 1 on failure.
   - Apply this fix across all adapters (`adapt_ghidra_findings`, `adapt_angr_findings`, `adapt_binja_findings`).
2. Add unit tests in `tests/unit/test_adapt_binary_sast.py` verifying that hex strings (e.g. `"0x4010a0"`, `"0X00401122"`) and invalid strings parse cleanly without raising `ValueError`.
3. Verify all tests pass with `pytest tests/unit/test_adapt_binary_sast.py`.
4. Commit with message: `fix(binary-sast): parse hexadecimal address offsets without ValueError (#57)`.
