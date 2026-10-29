# MITRE ATT&CK and ATLAS Technique Mapping

Authoritative mapping of the synthetic corpus's CWE classes to MITRE ATT&CK Enterprise Matrix
technique IDs and MITRE ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)
technique IDs.

Per constitution Principle V, this is an explicit, versioned, configurable data table, never
hardcoded within comparator logic. Every CWE class in `corpus/TAXONOMY.md` has an entry below.
If a CWE does not map cleanly to an ATT&CK or ATLAS technique, it is explicitly marked with
`none` in the Notes column rather than silently omitted.

| CWE | ATT&CK Technique(s) | ATLAS Technique(s) | Notes |
|---|---|---|---|
| CWE-020 | T1190 | — | Improper input validation leading to exploitation of public-facing applications |
| CWE-022 | T1083, T1005 | — | Path traversal / file discovery and unauthorized local data access |
| CWE-077 | T1059 | — | Command injection (subsumed by CWE-078) |
| CWE-078 | T1059 | — | OS command injection via command and scripting interpreter |
| CWE-079 | T1189, T1059.007 | — | Cross-site scripting (drive-by compromise, browser script execution) |
| CWE-089 | T1190 | — | SQL injection exploiting public-facing application database tier |
| CWE-094 | T1059 | — | Code injection via dynamic evaluation or function pointer invocation |
| CWE-119 | T1190, T1068 | — | Buffer boundary violation (subsumed by CWE-787/CWE-125) |
| CWE-125 | T1005 | — | Out-of-bounds read leading to memory disclosure / data harvesting |
| CWE-190 | T1190, T1068 | — | Integer overflow / wraparound enabling buffer exploitation or logic bypass |
| CWE-252 | T1190 | — | Unchecked return value leading to unexpected execution flow or loss of funds |
| CWE-269 | T1068, T1078 | — | Improper privilege management leading to privilege escalation |
| CWE-276 | — | — | none — default permissions flaw has no direct ATT&CK/ATLAS technique |
| CWE-287 | T1078, T1556 | — | Improper authentication / authentication bypass |
| CWE-306 | T1078, T1190 | — | Missing authentication for critical function |
| CWE-352 | T1189 | — | Cross-site request forgery |
| CWE-362 | T1068 | — | Race condition / concurrency synchronization error |
| CWE-416 | T1190, T1068 | — | Use-after-free heap exploitation |
| CWE-434 | T1105, T1190 | — | Unrestricted file upload / ingress tool transfer |
| CWE-476 | T1499 | — | NULL pointer dereference leading to endpoint denial of service |
| CWE-502 | T1055, T1190 | AML.T0010 | Deserialization of untrusted data (ML supply chain compromise) |
| CWE-787 | T1190, T1068 | — | Out-of-bounds write memory corruption |
| CWE-798 | T1552.001 | — | Hard-coded credentials in source code |
| CWE-841 | T1190 | — | Improper enforcement of behavioral workflow (smart contract reentrancy) |
| CWE-862 | T1068 | — | Missing authorization checks |
| CWE-863 | T1068 | — | Incorrect authorization enforcement |
| CWE-829 | T1195 | — | Inclusion of functionality from untrusted control sphere (arbitrary external call) |
| CWE-918 | T1190, T1090 | — | Server-side request forgery (public application exploitation and internal proxy) |
| CWE-327 | T1600 | — | Use of broken or risky cryptographic algorithm |
| CWE-328 | T1600, T1110.002 | — | Use of weak hash enabling credential or digest cracking |
| CWE-338 | T1600 | — | Use of cryptographically weak pseudo-random number generator |
| CWE-347 | T1550.001, T1078 | — | Improper verification of cryptographic signature (forged authentication tokens) |
| CWE-367 | T1068 | — | Time-of-check time-of-use (TOCTOU) filesystem race condition |
| CWE-611 | T1190, T1005 | — | Improper restriction of XML external entity (XXE) reference |
| CWE-776 | T1499 | — | Improper restriction of recursive entity references in DTDs (XML entity expansion DoS) |
| CWE-601 | T1566.002 | — | URL redirection to untrusted site (open redirect used for phishing link delivery) |
