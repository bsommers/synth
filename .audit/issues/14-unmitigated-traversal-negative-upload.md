# [bug] Unmitigated Path Traversal in Negative Upload Samples

## Problem
In `corpus/python/cwe-434-unrestricted-file-upload/negative_1.py:7`, `corpus/go/cwe-434-unrestricted-file-upload/negative_1.go:23`, `corpus/c/cwe-434-unrestricted-file-upload/negative_1.c:26`, and `corpus/java/cwe-434-unrestricted-file-upload/negative_1.java:14`, the sanitizer checks only the file extension (e.g. `.png`) but concatenates un-sanitized user filenames containing `../../` into file paths. The negative sample contains an active CWE-022 Path Traversal vulnerability.

## Proposed fix
Sanitize the base filename or generate a UUID filename (`uuid.uuid4().hex + ext`) before writing to disk.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
