# Cross-file CWE-327: Encryption execution sink
from Crypto.Cipher import DES


def run_cipher_encryption(cipher_type: str, key: bytes, plaintext: bytes) -> bytes:
    if cipher_type == "DES":
        # GOLD: CWE-327
        cipher = DES.new(key, DES.MODE_ECB)
        return cipher.encrypt(plaintext)
    raise ValueError("Unsupported cipher")
