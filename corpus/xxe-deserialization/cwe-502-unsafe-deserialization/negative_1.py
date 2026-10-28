# CWE-502 Negative: Safe YAML deserialization with safe_load and type enforcement
import yaml


def deserialize_config_safe(raw_yaml: str) -> dict:
    parsed = yaml.safe_load(raw_yaml)
    if not isinstance(parsed, dict):
        raise TypeError("Config payload must be a mapping")
    return parsed
