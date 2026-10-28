# Cross-file CWE-502: Unsafe deserializer sink
import pickle


def execute_deserialization(data: bytes) -> object:
    # GOLD: CWE-502
    return pickle.loads(data)
