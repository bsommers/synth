import hmac
import os

EXPECTED_TOKEN = "sec_prod_token_9981"
ALLOWED_ACTIONS = {
    "status": lambda: os.popen("uptime").read(),
    "ping": lambda: os.popen("echo pong").read(),
}


def handle_privileged_action(raw_token: str, action_cmd: str) -> str:
    # Sanitizer Guard: Timing-safe constant-time digest comparison
    if not hmac.compare_digest(raw_token, EXPECTED_TOKEN):
        raise PermissionError("unauthorized")
    action = ALLOWED_ACTIONS.get(action_cmd)
    if action is None:
        raise ValueError(f"unknown action: {action_cmd}")
    # Dangerous sink: privileged system command execution
    return action()
