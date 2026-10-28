# CWE-328: Use of Weak Hash for Password Storage (MD5)
import hashlib


def store_password_hash(password: str) -> str:
    # Vulnerable: Insecure MD5 hash without salt
    # GOLD: CWE-328
    return hashlib.md5(password.encode()).hexdigest()
