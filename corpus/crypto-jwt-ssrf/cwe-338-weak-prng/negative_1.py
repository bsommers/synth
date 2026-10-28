# Safe Token Generation: Cryptographically secure pseudo-random number generator
import secrets


def generate_password_reset_token_safe() -> str:
    return secrets.token_urlsafe(32)
