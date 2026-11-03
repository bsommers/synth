import ast


def parse_static_config_The_Safe_Way(raw_config_literal: str) -> dict:
    parsed = ast.literal_eval(raw_config_literal)
    if not isinstance(parsed, dict):
        raise TypeError("Configuration payload must be a dictionary literal")
    return {str(k): v for k, v in parsed.items() if isinstance(k, str)}
