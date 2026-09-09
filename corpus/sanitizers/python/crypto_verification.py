import hmac
import os

EXPECTED_TOKEN = "sec_prod_token_9981"

def handle_privileged_action(raw_token: str, action_cmd: str) -> str:
    # Sanitizer Guard: Timing-safe constant-time digest comparison
    if not hmac.compare_digest(raw_token, EXPECTED_TOKEN):
        raise PermissionError("unauthorized")
    # Dangerous sink: privileged system command execution
    return os.popen(action_cmd).read()
