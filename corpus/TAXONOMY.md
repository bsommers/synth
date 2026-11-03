# Corpus Taxonomy

Authoritative source for which CWE Top 25 classes apply to which language, how many vulnerable
variants each class requires, and why any class is omitted for a language. Every
`corpus/<language>/cwe-<id>-<slug>/` directory name and variant count derives from this table.
See [research.md #1](../specs/001-java-go-python-corpus/research.md) (taxonomy edition) and
[research.md #4](../specs/001-java-go-python-corpus/research.md) (variant strategy) for Java/Go/
Python; see [specs/002-rust-corpus/research.md](../specs/002-rust-corpus/research.md) (§4, §6,
§7, §8) for how every Rust decision below was reached; see
[specs/003-zig-corpus/research.md](../specs/003-zig-corpus/research.md) (§5, §6, §7, §8) for how
every Zig decision below was reached **independently** of Rust's; and see
[specs/004-c-corpus/research.md](../specs/004-c-corpus/research.md) (§5, §6, §7, §8) for how every
C decision below was reached independently of **both** — C has no `unsafe` keyword, no ownership
system, and no runtime safety checks or toggle, so its memory-safety decisions are re-derived from
the fact that memory unsafety in C is ungated and always available; and see
[specs/008-cpp-corpus/research.md](../specs/008-cpp-corpus/research.md) (§1, §2, §3) for how C++'s
hybrid paradigm pairs raw pointer arithmetic with modern RAII and smart pointer encapsulation.

**Edition**: CWE Top 25 Most Dangerous Software Weaknesses, 2023 (MITRE/CISA).

**Variant rule**: every applicable class requires exactly 2 vulnerable variants, plus 1 negative
sample, unless `needs_3rd_variant = yes`, in which case it requires exactly 3 vulnerable variants.

**Unsafe-boundary rule** (Rust only, `specs/002-rust-corpus/data-model.md`): a class flagged
`requires_unsafe_boundary_negative = yes` MUST additionally include at least one negative sample
whose `unsafe` block is actually sound in context (an explicit, immediately-preceding
bounds/validity check, or — for CWE-416 — a raw pointer never reused after `Box::from_raw`), so a
scanner cannot score well on that class merely by flagging every `unsafe` block. This is in
addition to, not a replacement for, the ordinary negative-sample requirement above, except for
CWE-416 where no ordinary-negative shape is meaningfully distinct (safe Rust cannot express a
use-after-free at all).

**Safety-boundary rule** (Zig only, `specs/003-zig-corpus/data-model.md`): a class flagged
`requires_safety_boundary_negative = yes` MUST additionally include at least one negative sample
using the same safety-disabling construct (`@setRuntimeSafety(false)`, `@ptrCast`, or
`@ptrFromInt`) in a way that is actually sound in context, so a scanner cannot score well on that
class merely by flagging every occurrence of the construct. Unlike Rust's rule, this set is
**not** the same five-to-seven classes by default — Zig's `false` classes (CWE-416, CWE-190,
CWE-362) involve no such construct at all, so there is nothing for a naive scanner to over-flag
and no boundary sample to construct; forcing one onto these classes would misrepresent Zig's
actual mechanism.

**Dangerous-function rule** (C only, `specs/004-c-corpus/data-model.md`): C has **no syntactic
danger marker at all** — no `unsafe` keyword, no safety toggle, no build mode that makes it safe.
`buf[i] = x` is the same syntax whether `i` is bounds-checked or attacker-controlled, so neither
rule above has anything to attach to. What survives is the *purpose*, not the mechanism: the cheap
heuristic a real C scanner actually uses is the **banned-function list** (flawfinder, RATS,
cppcheck, CERT C, Microsoft SDL `banned.h`), where a sound `strcpy` into a provably-large-enough
destination is indistinguishable *by name alone* from an overflowing one. A class flagged
`requires_dangerous_function_negative = yes` MUST therefore additionally include at least one
negative sample that **still calls the flagged function** — `strcpy`, `memcpy`, `strlen`, or
`system` — in a way that is provably sound in context. A negative sample that merely *avoids* the
call does not satisfy this rule, because it fails to exercise the by-name over-flagging axis at
all. C's set is keyed to a library-call name, not to any language construct, and is derived
independently: it is the narrowest of the three (4 classes) and is **not a subset of either**
other set.

**RAII-discipline rule** (C++ only, `specs/008-cpp-corpus/data-model.md`): C++ blends low-level
pointer operations with high-level RAII abstractions (`std::unique_ptr`, `std::shared_ptr`, custom
destructors, Rule of 5 resource management). Linters and naive static analyzers frequently flag
any manual resource deallocation (`delete`), raw pointer, or unmanaged buffer operation on sight.
A class flagged `requires_raii_discipline_negative = yes` MUST additionally include at least one
negative sample where raw memory or resource handles are managed soundly within an RAII wrapper
(ensuring deterministic destruction and eliminating dangling pointers/leaks), testing whether
scanners distinguish sound RAII encapsulation from genuine lifetime violations.

**Prototype-discipline rule** (JavaScript only, `specs/009-javascript-corpus/data-model.md`): JavaScript
operates in an event-driven, garbage-collected dynamic runtime. Naive static analysis tools and
linters frequently flag any dynamic property assignment `obj[key] = val`, `Object.assign()`, or
prototype access as Prototype Pollution or Code Injection. A class flagged
`requires_js_prototype_discipline_negative = yes` MUST additionally include at least one negative
sample demonstrating sound dynamic property access or object manipulation (using `Object.create(null)`,
`Map`, key allowlists, or defensive `hasOwnProperty` checks), penalizing scanners that flag dynamic
object manipulation by name or syntax alone.

**Safe-API discipline rule** (C# only, `specs/013-csharp-corpus/data-model.md`): C# operates in the
managed .NET CLR with strongly-typed memory and modern compiler-driven APIs. Linters and AST pattern
scanners often flag syntactic constructs like string interpolation `$"..."` or process invocations
regardless of whether parameters are safely escaped or bounded. A class flagged
`requires_csharp_safe_api_negative = yes` MUST additionally include at least one negative sample
demonstrating sound API usage (using `FromSqlInterpolated` parameterized `FormattableString`,
`ProcessStartInfo.ArgumentList` with `UseShellExecute = false`, `Path.GetFullPath` prefix canonicalization,
`System.Text.Json` typed deserialization, and bounded `Regex` with timeouts), penalizing scanners that
flag safe APIs by name or naive syntax alone.

**Type-guard discipline rule** (TypeScript only, `specs/016-typescript-corpus/data-model.md`): TypeScript
introduces structural static typing, type predicates (`val is T`), and branded nominal types on top of ECMAScript.
Naive AST pattern matchers frequently either flag safe type-guarded validation routines by mistake or fail to flag unsafe type
assertions (`x as string`). A class flagged `requires_ts_typeguard_discipline_negative = yes` MUST additionally include at
least one negative sample demonstrating sound type-guard predicate validation and nominal type discrimination
(using `val is ValidatedType`, branded type guards, or strict schema parser guards), penalizing scanners that ignore runtime type guards.

**PHP-discipline rule** (PHP only, `specs/017-php-corpus/spec.md`): PHP powers a large share of the web and dynamic server-side applications.
Naive AST pattern scanners and regex tools often flag any database query call, process execution (`shell_exec`), output rendering (`echo`),
path manipulation, or deserialization indiscriminately, without checking whether parameters are safely bound or escaped.
A class flagged `requires_php_discipline_negative = yes` MUST additionally include at least one negative sample demonstrating sound defensive
idioms (PDO parameterization, `escapeshellarg`, `htmlspecialchars`, `basename`/`realpath` prefix canonicalization, and `json_decode` structured parsing),
penalizing scanners that alert on safe patterns.

**Smart-contract safe discipline rule** (Solidity only, `specs/018-solidity-corpus/data-model.md`): Smart
contracts execute on the EVM where state changes are irreversible and financial assets are held directly.
Linters and static analyzers (such as Slither or Mythril) frequently flag any low-level call (`call{value: ...}`),
unchecked arithmetic block, state-changing transfer, or timestamp access without verifying canonical defensive patterns.
A class flagged `requires_safe_discipline_negative = yes` MUST additionally include at least one negative sample
demonstrating sound defensive patterns (Checks-Effects-Interactions, OpenZeppelin `ReentrancyGuard` `nonReentrant`,
`Ownable` `onlyOwner`, `SafeERC20` `safeTransfer`, `SafeMath` / Solidity 0.8+ checked math, or `msg.sender` authentication),
penalizing scanners that flag safe smart contract code on syntax alone.

**Flow-bearing rule** (all languages, `specs/005-interprocedural-depth/data-model.md`): a class
flagged `is_flow_bearing = true` is one whose flaw is an **untrusted source reaching a dangerous
sink**. Only these classes are eligible for *depth samples* — inter-procedural and cross-file
variants, where source and sink are separated by at least one function or file boundary — because
lengthening a call chain only adds discriminating power when there is a flow to follow. A class
flagged `false` has no source-to-sink path to lengthen: its flaw is a **missing check** (CWE-352,
CWE-862, CWE-476, CWE-287, CWE-306, CWE-863), a **hardcoded constant** (CWE-798, CWE-276), an
**ordering error** (CWE-269), a **temporal lifetime error** (CWE-416), or a **synchronization
error** (CWE-362). Wrapping such a flaw in extra functions would add reading burden without adding
signal — the same "added mass is not added signal" reasoning that keeps CWE-119 subsumed.

Unlike the boundary flags above, this column is deliberately **language-independent**: whether
a weakness consists of a data flow is a property of the weakness itself, not of any one language's
expression of it. CWE-089 is a flow in every language and CWE-798 is a constant in every language,
so one column is recorded rather than seven that would always agree.

CWE-434 is the borderline call and is flagged `true`: the uploaded filename genuinely flows from an
untrusted source to a filesystem sink, and the missing extension check sits on that path.

**Depth-sample coverage** (`specs/005-interprocedural-depth/`, `specs/006-depth-all-languages/`): a
class is eligible for depth samples in a given language when it is both applicable to that language
and `is_flow_bearing`. Eligibility is therefore *derived* from the columns above, never recorded
separately — Java 10 classes, Go 10, C# 10, Python 9 (no CWE-190), Javascript 9 (no CWE-190), Typescript 9 (no CWE-190), Php 9 (no CWE-190), Rust 12, Zig 12,
C 12, Cpp 12 (Rust/Zig/C/Cpp add CWE-787 and CWE-125). Three of these are **operator sinks**, where the
dangerous operation is a language operator rather than a library call: CWE-787 and CWE-125 (an unchecked
indexed access) and CWE-190 (an overflowing arithmetic expression). They are the corpus's sharpest
depth samples, because a name-based scanner has nothing to match on — `readings[index] = value` is
textually identical to every safe array write in the program, so a scanner either follows the flow or
scores zero.

| CWE | Slug | Name | Java | Go | Python | Rust | Zig | C | Cpp | Javascript | Csharp | Typescript | Php | needs_3rd_variant | is_flow_bearing | requires_unsafe_boundary_negative (Rust) | requires_safety_boundary_negative (Zig) | requires_dangerous_function_negative (C) | requires_raii_discipline_negative (Cpp) | requires_js_prototype_discipline_negative (JS) | requires_csharp_safe_api_negative (C#) | requires_ts_typeguard_discipline_negative (TS) | requires_php_discipline_negative (PHP) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CWE-787 | out-of-bounds-write | Out-of-bounds Write | omitted | omitted | omitted | yes | yes | yes | yes | omitted | omitted | omitted | omitted | no | true | yes | yes | yes | yes | no | no | no | no | Java/Go/Python/JS/TS/C#/PHP: no idiomatic equivalent in memory-managed runtimes. |
| CWE-079 | cross-site-scripting | Cross-Site Scripting | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | true | no | no | no | no | yes | no | yes | yes | PHP: htmlspecialchars() context escaping. |
| CWE-089 | sql-injection | SQL Injection | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | true | no | no | no | no | no | yes | no | yes | PHP: PDO parameterized prepared statements. |
| CWE-416 | use-after-free | Use After Free | omitted | omitted | omitted | yes | yes | yes | yes | omitted | omitted | omitted | omitted | no | **false** | yes | **no** | **no** | **yes** | no | no | no | no | Managed GC runtimes: class doesn't apply. |
| CWE-078 | os-command-injection | OS Command Injection | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | true | no | no | **yes** | no | no | yes | no | yes | PHP: escapeshellarg() argument quoting. |
| CWE-020 | improper-input-validation | Improper Input Validation | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | yes | yes | yes | no |  |
| CWE-125 | out-of-bounds-read | Out-of-bounds Read | omitted | omitted | omitted | yes | yes | yes | yes | omitted | omitted | omitted | omitted | no | true | yes | yes | yes | yes | no | no | no | no | Managed runtimes bounds-checked. |
| CWE-022 | path-traversal | Path Traversal | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | yes | yes | yes | yes | PHP: basename() and realpath() prefix validation. |
| CWE-352 | csrf | Cross-Site Request Forgery | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-434 | unrestricted-file-upload | Unrestricted Upload of File with Dangerous Type | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | no | no | no | no |  |
| CWE-862 | missing-authorization | Missing Authorization | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-476 | null-pointer-dereference | NULL Pointer Dereference | yes | yes | omitted | yes | yes | yes | yes | omitted | yes | omitted | omitted | no | **false** | yes | yes | **no** | **yes** | no | no | no | no | PHP: Modern PHP nullsafe operators and type checks avoid raw deref crashes. |
| CWE-287 | improper-authentication | Improper Authentication | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-190 | integer-overflow | Integer Overflow or Wraparound | yes | yes | omitted | yes | yes | yes | yes | omitted | yes | omitted | omitted | no | true | no | **no** | no | no | no | no | no | no | PHP: 64-bit integer overflow automatically promotes to float. |
| CWE-502 | deserialization-of-untrusted-data | Deserialization of Untrusted Data | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | true | yes | yes | yes | yes | yes | yes | yes | yes | PHP: json_decode() vs insecure unserialize(). |
| CWE-077 | command-injection-general | Command Injection (general) | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | — | — | — | — | — | — | — | — | — | — | Subsumed by CWE-078. |
| CWE-119 | memory-buffer-bounds | Improper Restriction of Operations within Memory Buffer Bounds | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | omitted | — | — | — | — | — | — | — | — | — | — | Subsumed by CWE-787/125. |
| CWE-798 | hardcoded-credentials | Use of Hard-coded Credentials | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-918 | ssrf | Server-Side Request Forgery | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | true | no | no | no | no | no | no | no | no |  |
| CWE-306 | missing-authentication-critical-function | Missing Authentication for Critical Function | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-362 | race-condition | Race Condition (Concurrent Execution, Improper Synchronization) | yes | yes | omitted | yes | yes | yes | yes | omitted | yes | omitted | omitted | no | **false** | yes | **no** | **no** | no | no | no | no | no | PHP share-nothing process-isolated execution model. |
| CWE-269 | improper-privilege-management | Improper Privilege Management | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-094 | code-injection | Code Injection | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | true | yes | yes | **no** | no | yes | no | yes | no |  |
| CWE-863 | incorrect-authorization | Incorrect Authorization | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |
| CWE-276 | incorrect-default-permissions | Incorrect Default Permissions | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | **false** | no | no | no | no | no | no | no | no |  |

**Totals**: Java 20 applicable classes, Go 20, Python 17, Rust 23, Zig 23, C 23, Cpp 23, Javascript 17, Csharp 20, Typescript 17, **Php 17** (237 total
across eleven languages). Three CWEs are flagged `needs_3rd_variant: yes` — CWE-079, CWE-089, CWE-078
— each applicable in all eleven languages.

The eight per-language boundary sets reflect each language's distinct safety model:

| | Rust (`unsafe` keyword) | Zig (`@setRuntimeSafety`) | C (banned function) | C++ (RAII encapsulation) | JavaScript (Prototype discipline) | C# (Safe API discipline) | TypeScript (Type-Guard discipline) | PHP (PHP discipline) |
|---|---|---|---|---|---|---|---|---|
| **Classes flagged** | CWE-787, 125, 416, 476, 362, 502, 094 | CWE-787, 125, 476, 502, 094 | CWE-787, 125, 502, **078** | CWE-787, 125, 416, 476, 502 | CWE-020, 022, 079, 094, 502 | CWE-020, 022, 078, 089, 502 | CWE-020, 022, 079, 094, 502 | CWE-089, 078, 079, 022, 502 |
| **Size** | 7 | 5 | **4** | **5** | **5** | **5** | **5** | **5** |

PHP's set comprises {CWE-089, CWE-078, CWE-079, CWE-022, CWE-502}, directly penalizing scanners
that flag safe PDO parameterization, `escapeshellarg`, `htmlspecialchars`, `basename`/`realpath`, and `json_decode` as insecure.

## Smart Contracts (Solidity) Taxonomy

Authoritative taxonomy for smart contract weaknesses in Solidity (`corpus/solidity/`), mapping MITRE CWE and Smart Contract Weakness Classification (SWC) across 10 contract classes.

| CWE | SWC | Slug | Name | Solidity | needs_3rd_variant | is_flow_bearing | requires_safe_discipline_negative | Notes |
|---|---|---|---|---|---|---|---|---|
| CWE-841 | SWC-107 | reentrancy | Reentrancy | yes | yes | true | yes | Raw call value transfer vs OpenZeppelin ReentrancyGuard nonReentrant & Checks-Effects-Interactions. |
| CWE-252 | SWC-104 | unchecked-call-return-value | Unchecked Call Return Value | yes | no | true | yes | Ignored raw call boolean vs require(success) / OpenZeppelin SafeERC20. |
| CWE-190 | SWC-101 | integer-overflow | Integer Overflow or Wraparound | yes | yes | true | yes | Unchecked blocks & truncation vs SafeMath & checked arithmetic in Solidity >=0.8. |
| CWE-862 | SWC-105 | missing-authorization | Missing Authorization | yes | no | false | yes | Unprotected sensitive functions (mint/selfdestruct) vs OpenZeppelin Ownable onlyOwner. |
| CWE-287 | SWC-115 | improper-authentication | Improper Authentication | yes | no | false | yes | tx.origin phishing vs msg.sender authentication & secure signature verification. |
| CWE-798 | SWC-100 | hardcoded-credentials | Use of Hard-coded Credentials | yes | no | false | no | Hardcoded private keys/secrets in bytecode vs dynamic parameterization. |
| CWE-362 | SWC-116 | race-condition | Race Condition (Timestamp Dependence) | yes | no | false | no | Miner-manipulated block.timestamp vs verifiable randomness / multi-block delay. |
| CWE-276 | SWC-100 | incorrect-default-permissions | Incorrect Default Permissions | yes | no | false | no | Public visibility on internal state function vs explicit internal/private. |
| CWE-020 | SWC-128 | improper-input-validation | Improper Input Validation | yes | no | true | no | Zero-address checks & unbounded loop limits vs unvalidated input. |
| CWE-829 | SWC-112 | untrusted-call | Inclusion of Functionality from Untrusted Control Sphere (Arbitrary External Call) | yes | no | true | no | Arbitrary external call/delegatecall to untrusted address vs target allowlist. |

**Solidity Totals**: 10 applicable classes (22 single-function variants, 10 inter-procedural depth variants, 7 cross-file depth variants, 39 total findings). Two classes are flagged `needs_3rd_variant: yes` (CWE-841 and CWE-190).

Solidity's safe discipline set comprises {CWE-841, CWE-252, CWE-190, CWE-862, CWE-287}, directly penalizing scanners that flag sound contracts implementing OpenZeppelin defenses (`ReentrancyGuard`, `SafeERC20`, `SafeMath`, `Ownable`, and `msg.sender` authentication).

## Tier 2 Modern Weaknesses Taxonomy (Phase 2 Suites)

Authoritative taxonomy for On-The-Cusp and Tier-2 weakness suites across Cryptography/JWT/SSRF (`corpus/crypto-jwt-ssrf/`), Concurrency & TOCTOU (`corpus/concurrency-toctou/`), XML/XXE & Deserialization (`corpus/xxe-deserialization/`), and the Flawed-vs-Flawless Sanitizer Bypass Matrix (`corpus/sanitizer-bypass/`, 4 languages per class: Python, JavaScript, Java, Go).

| CWE | Suite | Slug | Name | is_flow_bearing | Defensive Discipline Axis |
|---|---|---|---|---|---|
| CWE-327 | crypto-jwt-ssrf | broken-crypto | Use of a Broken or Risky Cryptographic Algorithm | true | AES-GCM with fresh CSPRNG nonces vs AES-ECB / static CBC IVs. |
| CWE-328 | crypto-jwt-ssrf | weak-hash | Use of Weak Hash | true | Salted Argon2/PBKDF2/HMAC-SHA256 vs unsalted MD5/SHA-1 digest. |
| CWE-338 | crypto-jwt-ssrf | weak-prng | Use of Cryptographically Weak PRNG | true | CSPRNG (`secrets`, `crypto.randomBytes`, `crypto/rand`) vs deterministic PRNG (`random`, `Math.random`). |
| CWE-347 | crypto-jwt-ssrf | jwt-validation | Improper Verification of Cryptographic Signature | true | Pinned asymmetric/symmetric algorithms & claim verification vs `verify_signature=False` / `alg: none`. |
| CWE-798 | crypto-jwt-ssrf | cloud-kms-secrets | Use of Hard-coded Credentials | false | KMS / environment secret injection vs hardcoded private keys and API tokens. |
| CWE-918 | crypto-jwt-ssrf | ssrf-bypass | Server-Side Request Forgery (Allowlist & IP Bypass) | true | Canonical URL parsing + DNS resolution + private IP range blocking vs unanchored prefix checks. |
| CWE-367 | concurrency-toctou | toctou-filesystem | Time-of-check Time-of-use (TOCTOU) Race Condition | true | Atomic `O_CREAT \| O_EXCL \| O_NOFOLLOW` descriptor operations vs `stat`/`access` then `open`. |
| CWE-362 | concurrency-toctou | shared-state-race | Concurrent Execution using Shared Resource with Improper Synchronization | false | Mutexes (`sync.Mutex`, `std::lock_guard`, `asyncio.Lock`) & atomic CAS vs unguarded check-then-act. |
| CWE-611 | xxe-deserialization | xxe-injection | Improper Restriction of XML External Entity Reference | true | DTD-disabled XML parsing (`resolve_entities=False`, `FEATURE_SECURE_PROCESSING`) vs external entity resolution. |
| CWE-776 | xxe-deserialization | xml-entity-expansion | Improper Restriction of Recursive Entity References in DTDs | true | Entity expansion limits and `forbid_dtd=True` vs unguarded DTD entity expansion (Billion Laughs). |
| CWE-502 | xxe-deserialization | unsafe-deserialization | Deserialization of Untrusted Data | true | Safe schema-validated loaders (`yaml.safe_load`, `ObjectInputFilter`, `json_decode`) vs arbitrary object graphs. |
| CWE-022 | sanitizer-bypass | single-pass-path-strip | Improper Limitation of a Pathname to a Restricted Directory | true | Resolve + base-directory prefix check vs single-pass `replace("../", "")` (bypassed by `....//`). |
| CWE-601 | sanitizer-bypass | unanchored-redirect-regex | URL Redirection to Untrusted Site | true | Parsed-hostname allowlist vs unanchored `^https://example.com` prefix regex (bypassed by `example.com.evil.test`). |
| CWE-079 | sanitizer-bypass | incomplete-xss-blacklist | Improper Neutralization of Input During Web Page Generation | true | Context-aware output escaping vs `<script>`-only blacklist stripping. |




