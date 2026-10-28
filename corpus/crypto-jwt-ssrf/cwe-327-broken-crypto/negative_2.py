# Safe Cryptographic Operation: ChaCha20-Poly1305 with fresh nonce per operation
import os
from Crypto.Cipher import ChaCha20_Poly1305


def encrypt_record_chacha(key: bytes, plaintext: bytes) -> tuple[bytes, bytes, bytes]:
    nonce = os.urandom(12)
    cipher = ChaCha20_Poly1305.new(key=key, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    return nonce, ciphertext, tag
