# Cross-file CWE-502 Negative: Safe JSON deserialization component
import json


def execute_safe_deserialization(data: str) -> dict:
    result = json.loads(data)
    if not isinstance(result, dict):
        raise TypeError("Parsed payload must be a dictionary")
    return result
