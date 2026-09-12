# [bug] Insecure Shell Execution in Timing-Safe Sanitizers

## Problem
In `corpus/sanitizers/python/crypto_verification.py:11`, `corpus/sanitizers/javascript/crypto_verification.js:13`, `corpus/sanitizers/java/CryptoVerification.java:15`, and `corpus/sanitizers/go/crypto_verification.go:17`, the timing-safe token verification function passes caller-controlled command strings directly into shell execution sinks (`subprocess.check_output`, `child_process.exec`, `Runtime.exec`). While timing attacks are mitigated, the negative sample is vulnerable to CWE-078 OS Command Injection.

## Proposed fix
Use an allowlist of fixed commands or arguments to eliminate the secondary CWE-078 flaw from the negative sample.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
