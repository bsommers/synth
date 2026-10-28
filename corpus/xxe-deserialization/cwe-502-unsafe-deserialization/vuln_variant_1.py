# CWE-502: Deserialization of Untrusted Data via Python pickle
import pickle


def deserialize_user_payload(raw_data: bytes) -> object:
    # GOLD: CWE-502
    return pickle.loads(raw_data)
