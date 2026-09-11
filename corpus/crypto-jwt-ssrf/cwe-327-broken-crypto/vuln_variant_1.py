# CWE-327: Use of Broken/Insecure Cryptographic Algorithm (ECB Mode)
from Crypto.Cipher import AES

def encrypt_user_payload(key: bytes, plaintext: bytes) -> bytes:
    # Vulnerable: ECB mode leaks pattern structure and does not provide semantic security
    # GOLD: CWE-327
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.encrypt(plaintext)
