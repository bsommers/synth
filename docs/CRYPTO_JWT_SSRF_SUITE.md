# Cryptographic Misuse, JWT & SSRF Bypass Suite

## Overview
The Crypto, JWT & SSRF Suite (`corpus/crypto-jwt-ssrf/`) provides benchmark samples for semantic security weaknesses that cannot be identified purely through dangerous API name-matching. The suite spans 6 vulnerability classes, 19 gold findings, and polyglot implementations across Python, Go, JavaScript, Java, and C#.

---

## Weakness Classes Covered

### 1. CWE-327: Broken / Insecure Cryptography
- **Single-Function Variants**:
  - `vuln_variant_1.py`: AES in Electronic Codebook (ECB) mode leaking plaintext block patterns.
  - `vuln_variant_2.py`: Static/reused initialization vector in CBC mode across message encryptions.
- **Defensive Counterparts**:
  - `negative_1.py`: Authenticated AES-GCM encryption with fresh 12-byte CSPRNG nonce per message.
  - `negative_2.py`: ChaCha20-Poly1305 authenticated encryption with fresh nonce.
- **Depth Shapes**:
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: Inter-procedural configuration passing weak DES cipher to encryption helper.
  - `vuln_crossfile_1/` / `negative_crossfile_1/`: Cross-file key loader and cipher execution sink (`key_loader.py` -> `cipher_sink.py`).

### 2. CWE-328: Use of Weak Hash
- **Single-Function Variants**:
  - `vuln_variant_1.py`: Unsalted MD5 password hashing (`hashlib.md5`).
  - `vuln_variant_2.go`: Collision-prone SHA-1 password digest (`crypto/sha1`).
- **Defensive Counterparts**:
  - `negative_1.py`: PBKDF2-HMAC-SHA256 with 16-byte CSPRNG salt and high iteration count.
  - `negative_2.go`: HMAC-SHA256 message authentication with secret key (`crypto/hmac`).
- **Depth Shapes**:
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: Inter-procedural authentication entrypoint passing raw password to hash helper.

### 3. CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
- **Single-Function Variants**:
  - `vuln_variant_1.py`: Predictable Mersenne Twister PRNG (`random.choice`) generating password reset tokens.
  - `vuln_variant_2.js`: Predictable JavaScript `Math.random()` generating session tokens.
- **Defensive Counterparts**:
  - `negative_1.py`: Cryptographically secure token generation via `secrets.token_urlsafe(32)`.
  - `negative_2.js`: Cryptographically secure Node.js `crypto.randomBytes(32)` hex token generation.
- **Depth Shapes**:
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: Inter-procedural handler dispatching seeded PRNG generator to token helper.

### 4. CWE-347: Improper JWT Verification
- **Single-Function Variants**:
  - `vuln_variant_1.py`: Signature verification explicitly disabled via decode options (`verify_signature: False`).
  - `vuln_variant_2.py`: Acceptance of insecure unsigned `"none"` algorithm in accepted algorithms list.
- **Defensive Counterparts**:
  - `negative_1.py`: Enforcing pinned HS256 algorithm and mandatory expiration/issued-at validation.
  - `negative_2.py`: Enforcing RS256 asymmetric public key verification with strict audience and issuer validation.
- **Depth Shapes**:
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: Inter-procedural authentication caller passing decode options to JWT parsing helper.

### 5. CWE-798: Hardcoded Credentials / Cloud KMS Secrets
- **Single-Function Variants**:
  - `vuln_variant_1.java`: Hardcoded HMAC signing secret embedded directly in Java class field.
  - `vuln_variant_2.cs`: Hardcoded JWT signing secret constant in C# class.
- **Defensive Counterparts**:
  - `negative_1.java`: Loading signing secret from runtime environment via `System.getenv("SIGNING_KEY")`.
  - `negative_2.cs`: Loading signing secret from runtime environment via `Environment.GetEnvironmentVariable("SIGNING_KEY")`.
- **Depth Shapes**:
  - Single-function cross-language coverage (Java, C#).

### 6. CWE-918: Server-Side Request Forgery (SSRF) with Bypassable Allowlist
- **Single-Function Variants**:
  - `vuln_variant_1.py`: Unanchored prefix bypass (`.startswith("https://api.example.com")`) bypassed by subdomain suffixes.
  - `vuln_variant_2.py`: Cloud metadata bypass requesting `169.254.169.254` via integer/decimal representation (`2852039166`).
- **Defensive Counterparts**:
  - `negative_1.py`: Strict domain allowlist with socket DNS resolution and private/loopback/link-local address filtering.
  - `negative_2.py`: DNS pinning with static IP lookup and host header validation.
- **Depth Shapes**:
  - `vuln_interproc_1.py` / `negative_interproc_1.py`: Inter-procedural URL builder composing unvalidated endpoints into HTTP client sink.
  - `vuln_crossfile_1/` / `negative_crossfile_1/`: Cross-file request builder and HTTP client sink (`url_builder.py` -> `http_client.py`).

---

## Corpus Depth & Polyglot Summary

| CWE Class | Name | Languages | Single-Func | Interproc | Cross-File | Total Gold Findings |
|---|---|---|---|---|---|---|
| **CWE-327** | Broken Cryptography | Python | 2 | 1 | 1 | 4 |
| **CWE-328** | Weak Hash | Python, Go | 2 | 1 | 0 | 3 |
| **CWE-338** | Weak PRNG | Python, JavaScript | 2 | 1 | 0 | 3 |
| **CWE-347** | JWT Validation | Python | 2 | 1 | 0 | 3 |
| **CWE-798** | Hardcoded Secrets | Java, C# | 2 | 0 | 0 | 2 |
| **CWE-918** | SSRF Bypass | Python | 2 | 1 | 1 | 4 |
| **Total** | | **5 Languages** | **12** | **5** | **2** | **19** |

- **Flow Fidelity**: All 7 depth findings (5 inter-procedural + 2 cross-file) include complete SARIF `codeFlows` tracing the path from source to sink.
- **Negative Balance**: Every vulnerable pattern is paired with corresponding negative samples rejecting false positives.
