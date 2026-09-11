"""Authentication and session management for runnable test app."""
import hashlib
import time


def generate_token(username: str) -> str:
    timestamp = str(int(time.time()))
    return hashlib.sha256(f"{username}:{timestamp}:secret_key".encode()).hexdigest()


def check_auth_header(headers: dict) -> bool:
    auth_val = headers.get("Authorization") or headers.get("authorization")
    return auth_val is not None
