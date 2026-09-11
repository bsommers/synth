# Cryptographic Misuse, JWT & SSRF Bypass Suite

## Overview
The Crypto, JWT & SSRF Suite (`corpus/crypto-jwt-ssrf/`) provides benchmark samples for semantic security weaknesses that cannot be identified purely through dangerous API name-matching.

---

## Weakness Classes Covered

### 1. CWE-327: Broken / Insecure Cryptography
- **ECB Mode**: AES in Electronic Codebook mode leaking plaintext block patterns.
- **Static IV in CBC**: Reusing constant zero initialization vector across message encryptions.
- **Defensive Counterpart**: Authenticated AES-GCM encryption with fresh 12-byte CSPRNG nonces per message.

### 2. CWE-347: Improper JWT Verification
- **Unverified Signatures**: Explicitly disabling signature verification via decode options.
- **Algorithm "none" Confusion**: Permitting insecure unsigned tokens in accepted algorithms list.
- **Defensive Counterpart**: Enforcing pinned symmetric or asymmetric algorithms with mandatory expiration checks.

### 3. CWE-918: Server-Side Request Forgery (SSRF) with Bypassable Allowlist
- **Unanchored Prefix Bypass**: `.startswith("https://api.example.com")` bypassed by attacker-controlled subdomain suffixes.
- **Cloud Metadata Decimal Encoding**: Requesting AWS/GCP metadata (`169.254.169.254`) via integer / decimal representation (`2852039166`).
- **Defensive Counterpart**: Strict host whitelist validation paired with socket IP resolution and private/loopback/link-local address filtering.
