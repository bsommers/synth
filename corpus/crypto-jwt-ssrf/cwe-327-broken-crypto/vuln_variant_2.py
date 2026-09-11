# CWE-327: Static/Hardcoded IV in CBC Mode
from Crypto.Cipher import AES

# Insecure static IV reused across all encryptions
STATIC_IV = b"\x00" * 16

def encrypt_record(key: bytes, plaintext: bytes) -> bytes:
    # GOLD: CWE-327
    cipher = AES.new(key, AES.MODE_CBC, iv=STATIC_IV)
    return cipher.encrypt(plaintext)
