# Cross-file CWE-502 Negative: Loader decodes data and passes to safe JSON deserializer
import base64
from deserializer import execute_safe_deserialization


def process_serialized_session_safe(token_str: str) -> dict:
    decoded_json = base64.b64decode(token_str).decode("utf-8")
    return execute_safe_deserialization(decoded_json)
