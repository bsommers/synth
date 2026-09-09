# Data Model: Advanced Sanitizer & Defensive Guard Matrix

## 1. Defensive Guard Dimensions

| Category | Idiom Description | Example Constructs | Target CWE Weakness Checked |
|---|---|---|---|
| `type_coercion` | Numeric/boolean conversion | `int(x)`, `Number(x)`, `Integer.parseInt(x)`, `strconv.Atoi(x)` | CWE-020, CWE-078, CWE-190 |
| `allowlist_lookup` | Immutable collection inclusion | `x in ALLOWED_SET`, `ALLOWED.has(x)`, `ALLOWED.contains(x)` | CWE-020, CWE-022, CWE-089 |
| `regex_validation` | Strict anchored regex matching | `re.fullmatch(r"^[a-z0-9_-]+$", x)`, `/^[a-z0-9_-]+$/` | CWE-020, CWE-078, CWE-094 |
| `path_canonicalization` | Path resolution with prefix check | `os.path.abspath(p).startswith(base)`, `path.resolve(p)` | CWE-022, CWE-434 |
| `contextual_escaping` | Entity encoding or parameterization | `html.escape(x)`, `HtmlUtils.htmlEscape(x)` | CWE-079, CWE-089 |
| `crypto_verification` | Constant-time token verification | `hmac.compare_digest(a, b)`, `crypto.timingSafeEqual(a, b)` | CWE-287, CWE-352, CWE-798 |

## 2. Directory Layout

```
corpus/sanitizers/
├── python/
│   ├── type_coercion.py
│   ├── allowlist_lookup.py
│   ├── regex_validation.py
│   ├── path_canonicalization.py
│   ├── contextual_escaping.py
│   └── crypto_verification.py
├── javascript/
│   ├── type_coercion.js
│   ├── allowlist_lookup.js
│   ├── regex_validation.js
│   ├── path_canonicalization.js
│   ├── contextual_escaping.js
│   └── crypto_verification.js
├── java/
│   ├── TypeCoercion.java
│   ├── AllowlistLookup.java
│   ├── RegexValidation.java
│   ├── PathCanonicalization.java
│   ├── ContextualEscaping.java
│   └── CryptoVerification.java
└── go/
    ├── type_coercion.go
    ├── allowlist_lookup.go
    ├── regex_validation.go
    ├── path_canonicalization.go
    ├── contextual_escaping.go
    └── crypto_verification.go
```
