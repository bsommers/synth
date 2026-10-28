# Safe inter-procedural cryptographic flow: AES-GCM with fresh nonce
import os
from Crypto.Cipher import AES


def configure_session_cipher_safe(key: bytes, data: bytes) -> tuple[bytes, bytes, bytes]:
    nonce = os.urandom(12)
    return _initialize_and_encrypt(AES, key, nonce, data)


def _initialize_and_encrypt(factory, key: bytes, nonce: bytes, payload: bytes) -> tuple[bytes, bytes, bytes]:
    cipher = factory.new(key, factory.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(payload)
    return nonce, ciphertext, tag
