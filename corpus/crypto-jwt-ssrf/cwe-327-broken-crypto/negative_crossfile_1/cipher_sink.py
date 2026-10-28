# Safe cross-file cryptography: AES-GCM encryption sink
from Crypto.Cipher import AES


def run_safe_cipher_encryption(key: bytes, nonce: bytes, plaintext: bytes) -> tuple[bytes, bytes, bytes]:
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    return nonce, ciphertext, tag
