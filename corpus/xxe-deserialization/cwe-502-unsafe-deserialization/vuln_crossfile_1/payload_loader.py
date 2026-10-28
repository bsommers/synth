# Cross-file CWE-502: Ingestion module loads serialized token and delegates
import base64
from deserializer import execute_deserialization


def process_serialized_session(token_str: str) -> object:
    # SOURCE: CWE-502
    serialized_bytes = base64.b64decode(token_str)
    return execute_deserialization(serialized_bytes)
