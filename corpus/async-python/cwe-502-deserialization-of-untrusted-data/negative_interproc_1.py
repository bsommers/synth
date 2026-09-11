"""Path-sanitized: the payload's signature is verified one function before the sink."""
import asyncio
import hmac
import pickle

_SIGNING_KEY = b"placeholder-not-a-real-key"


async def handle_session_cookie(request):
    payload = request["cookies"]["session"].encode()
    signature = request["cookies"]["session_sig"]
    return await _verify_and_load(payload, signature)


async def _verify_and_load(payload, signature):
    expected = hmac.new(_SIGNING_KEY, payload, "sha256").hexdigest()
    if not hmac.compare_digest(expected, signature):  # sanitizer: rejects untrusted bytes
        raise ValueError("session signature mismatch")
    return await _load(payload)


async def _load(raw_bytes):
    return pickle.loads(raw_bytes)
