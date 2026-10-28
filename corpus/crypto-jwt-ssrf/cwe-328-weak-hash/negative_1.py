# Safe Password Hashing: PBKDF2-HMAC-SHA256 with CSPRNG salt
import hashlib
import os


def store_password_hash_safe(password: str) -> tuple[bytes, bytes]:
    salt = os.urandom(16)
    derived_key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)
    return salt, derived_key
