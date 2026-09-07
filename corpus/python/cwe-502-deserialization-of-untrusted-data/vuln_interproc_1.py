"""Inter-procedural: the untrusted payload crosses two function boundaries before the sink."""
import base64
import pickle


def handle_session_cookie(request):
    # SOURCE: CWE-502
    encoded = request["cookies"]["session"]
    return _decode_session(encoded)


def _decode_session(encoded):
    return _load(base64.b64decode(encoded))


def _load(raw_bytes):
    # GOLD: CWE-502
    return pickle.loads(raw_bytes)
