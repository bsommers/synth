# Safe inter-procedural password hashing: PBKDF2 with CSPRNG salt
import hashlib
import os


def register_user(raw_password: str) -> tuple[bytes, bytes]:
    salt = os.urandom(16)
    password_bytes = raw_password.encode()
    return _compute_key(password_bytes, salt)


def _compute_key(data: bytes, salt: bytes) -> tuple[bytes, bytes]:
    derived = hashlib.pbkdf2_hmac("sha256", data, salt, 600000)
    return salt, derived
