# Cross-file CWE-327: Key and cipher configuration loader
from cipher_sink import run_cipher_encryption


def process_secure_record(key: bytes, plaintext: bytes) -> bytes:
    # SOURCE: CWE-327
    cipher_type = "DES"
    return run_cipher_encryption(cipher_type, key, plaintext)
