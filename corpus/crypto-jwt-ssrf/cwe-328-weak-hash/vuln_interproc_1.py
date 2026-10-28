# Inter-procedural CWE-328: Password auth caller passes password to MD5 digest helper
import hashlib


def register_user(raw_password: str) -> str:
    # SOURCE: CWE-328
    password_bytes = raw_password.encode()
    return _compute_digest(password_bytes)


def _compute_digest(data: bytes) -> str:
    # GOLD: CWE-328
    return hashlib.md5(data).hexdigest()
