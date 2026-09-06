"""Path-sanitized: the payload's signature is verified one function before the sink.

The flow reaches pickle.loads, but only for bytes proven to be server-issued.
"""
import hmac
import pickle

_SIGNING_KEY = b"placeholder-not-a-real-key"


def handle_session_cookie(request):
    payload = request["cookies"]["session"]
    signature = request["cookies"]["session_sig"]
    return _verify_and_load(payload, signature)


def _verify_and_load(payload, signature):
    expected = hmac.new(_SIGNING_KEY, payload, "sha256").hexdigest()
    if not hmac.compare_digest(expected, signature):  # sanitizer: rejects untrusted bytes
        raise ValueError("session signature mismatch")
    return _load(payload)


def _load(raw_bytes):
    return pickle.loads(raw_bytes)
