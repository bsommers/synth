# [bug] Hexadecimal Address Offset Crash in adapt_binary_sast.py

## Problem
In `tools/adapt_binary_sast.py` (lines 33, 57, 81), `int(item.get("address_offset", 1))` assumes a decimal integer string. Disassemblers and decompilers (Ghidra, angr, Binary Ninja) routinely output hexadecimal strings (e.g., `"0x004010a0"`), triggering unhandled `ValueError: invalid literal for int() with base 10`.

## Proposed fix
Parse address offsets using base 0 auto-detection:
```python
raw_line = item.get("line", item.get("line_number", item.get("address_offset", 1)))
try:
    line = int(str(raw_line), 0)
except (ValueError, TypeError):
    line = 1
```

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
