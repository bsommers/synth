# Safe inter-procedural token generation: Using CSPRNG secrets module
import secrets


def handle_token_request(account_id: str) -> str:
    token_len = 32
    return _dispatch_token(token_len)


def _dispatch_token(length: int) -> str:
    return secrets.token_urlsafe(length)
