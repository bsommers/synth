# Safe cross-file cryptography: Key and nonce loader
import os
from cipher_sink import run_safe_cipher_encryption


def process_secure_record_safe(key: bytes, plaintext: bytes) -> tuple[bytes, bytes, bytes]:
    nonce = os.urandom(12)
    return run_safe_cipher_encryption(key, nonce, plaintext)
