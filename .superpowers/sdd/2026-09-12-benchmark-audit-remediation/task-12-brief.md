### Task 12: Fix Secondary Flaws in Timing-Safe Sanitizers & Upload Negatives (#64, #65)

**Files:**
- Modify: `corpus/sanitizers/python/crypto_verification.py`
- Modify: `corpus/sanitizers/javascript/crypto_verification.js`
- Modify: `corpus/sanitizers/go/crypto_verification.go`
- Modify: All `corpus/*/cwe-434-unrestricted-file-upload/negative_1.*` files (16 files across languages)
- Test: `tests/contract/test_sanitizer_matrix.py`, `tests/contract/test_python_path_sanitized_discipline.py`

**Background (Read carefully):**

### Sanitizer flaw — crypto_verification.*

The crypto_verification sanitizers are supposed to demonstrate timing-safe token checking.
Currently `corpus/sanitizers/python/crypto_verification.py` contains:
```python
import hmac
import os
EXPECTED_TOKEN = "sec_prod_token_9981"
def handle_privileged_action(raw_token: str, action_cmd: str) -> str:
    # Sanitizer Guard: Timing-safe constant-time digest comparison
    if not hmac.compare_digest(raw_token, EXPECTED_TOKEN):
        raise PermissionError("unauthorized")
    # Dangerous sink: privileged system command execution
    return os.popen(action_cmd).read()
```

**Problem:** After the timing-safe auth check, the function still executes `os.popen(action_cmd)` — a shell command injection sink. The sanitizer claims to prevent unauthorized access but introduces a secondary command injection (CWE-078). The `action_cmd` parameter is user-controlled and passed directly to the shell.

**Fix:** Replace the `os.popen(action_cmd)` shell execution with a safe allowlisted dictionary action lookup. Example fix for Python:
```python
import hmac
EXPECTED_TOKEN = "sec_prod_token_9981"
ALLOWED_ACTIONS = {
    "status": lambda: "OK",
    "ping": lambda: "pong",
}
def handle_privileged_action(raw_token: str, action_cmd: str) -> str:
    if not hmac.compare_digest(raw_token, EXPECTED_TOKEN):
        raise PermissionError("unauthorized")
    action = ALLOWED_ACTIONS.get(action_cmd)
    if action is None:
        raise ValueError(f"unknown action: {action_cmd}")
    return action()
```
Apply the equivalent fix in JS and Go versions — remove any shell/exec/popen call, replace with an allowlisted action map.

**Note:** If `corpus/sanitizers/java/` does NOT have a `crypto_verification.java`, skip it (confirmed: only python, javascript, go exist).

### Upload negative flaw — cwe-434 negatives use path concatenation

Many `corpus/*/cwe-434-unrestricted-file-upload/negative_1.*` files sanitize the file extension but still use raw string path concatenation (`upload_dir + "/" + filename`), which allows path traversal via filenames like `../../etc/passwd.pdf`. This introduces a secondary CWE-022.

**Fix:** Replace path concatenation with UUID-based filename generation. The safe version uses `uuid.uuid4()` (or equivalent in each language) to generate a random filename preserving the extension, eliminating path traversal.

Example Python fix:
```python
import uuid
import os
ALLOWED_EXTENSIONS = (".png", ".jpg", ".jpeg", ".pdf")
def save_upload(upload_dir, filename, content):
    ext = os.path.splitext(filename.lower())[1]
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("file type not allowed")
    safe_name = str(uuid.uuid4()) + ext
    with open(os.path.join(upload_dir, safe_name), "wb") as f:
        f.write(content)
```
Apply equivalent fixes in all 16 language files. Use language-native UUID/random filename generation (stdlib only — no external packages):
- Python: `uuid.uuid4()`
- Go: `crypto/rand` or `math/rand`-based hex string
- Java: `UUID.randomUUID()`
- C/C++: can use mkstemp pattern or just a counter-based name
- JavaScript/TypeScript: `crypto.randomUUID()` or `Math.random().toString(36)`
- Rust: use a timestamp+extension approach (no uuid in stdlib)
- PHP: `uniqid('', true)` or `bin2hex(random_bytes(16))`
- C#: `Guid.NewGuid().ToString()`
- Zig: simple counter or timestamp-based

**Important:** Preserve file extension from original filename (only the extension matters for the ALLOWED check). The safe_name must be unpredictable.

**Requirements:**
1. Fix all three crypto_verification sanitizer files (python, javascript, go)
2. Fix all 16 negative_1.* upload files across all languages
3. Run: `pytest tests/contract/test_sanitizer_matrix.py tests/contract/test_python_path_sanitized_discipline.py -v`
4. Run: `pytest tests/ -q` — verify no regressions
5. **Do NOT regenerate any gold.sarif.json files** — these are sanitizer/negative changes only, gold markers are not touched
6. Commit: `fix(corpus): eliminate secondary command injection in sanitizers and path traversal in upload negatives (#64, #65)`

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-12-report.md`
