# Inter-procedural CWE-502: Caller decodes base64 session and passes bytes to pickle sink
import base64
import pickle


def load_session_token(encoded_cookie: str) -> object:
    # SOURCE: CWE-502
    payload_bytes = base64.b64decode(encoded_cookie)
    return _unpickle_object(payload_bytes)


def _unpickle_object(data: bytes) -> object:
    # GOLD: CWE-502
    return pickle.loads(data)
