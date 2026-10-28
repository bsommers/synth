# CWE-338: Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)
import random
import string


def generate_password_reset_token() -> str:
    # Vulnerable: random.choice uses Mersenne Twister PRNG for security-critical token
    # GOLD: CWE-338
    return "".join(random.choice(string.ascii_letters + string.digits) for _ in range(32))
