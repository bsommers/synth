import json

REQUIRED_KEYS = frozenset({"version", "job_type", "retry_limit"})


def load_job_manifest(raw_payload: str) -> dict:
    doc = json.loads(raw_payload)
    if not isinstance(doc, dict) or not REQUIRED_KEYS.issubset(doc.keys()):
        raise ValueError("Malformed job manifest schema")
    if not isinstance(doc["retry_limit"], int) or not (0 <= doc["retry_limit"] <= 10):
        raise ValueError("Invalid retry_limit")
    return {"version": int(doc["version"]), "job_type": str(doc["job_type"]), "retry_limit": doc["retry_limit"]}
