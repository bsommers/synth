# Inter-procedural CWE-327: Caller configures insecure DES cipher and passes to sink helper
from Crypto.Cipher import DES


def configure_session_cipher(key: bytes, data: bytes) -> bytes:
    # SOURCE: CWE-327
    cipher_factory = DES
    return _initialize_and_encrypt(cipher_factory, key, data)


def _initialize_and_encrypt(factory, key: bytes, payload: bytes) -> bytes:
    # GOLD: CWE-327
    cipher = factory.new(key, factory.MODE_ECB)
    return cipher.encrypt(payload)
