import os

def handle_request(raw_count_str: str) -> str:
    # Sanitizer Guard: Type coercion converts untrusted string to integer
    count = int(raw_count_str)
    # Dangerous sink: system command
    return os.popen(f"echo {count}").read()
