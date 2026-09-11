# Safe Cryptographic Operation: AES-GCM with fresh random nonce per operation
import os
from Crypto.Cipher import AES

def encrypt_record_safe(key: bytes, plaintext: bytes) -> tuple[bytes, bytes, bytes]:
    # Secure: 12-byte random nonce generated per message
    nonce = os.urandom(12)
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    return nonce, ciphertext, tag
