# ALERT: HIGH SEVERITY OS COMMAND INJECTION ON LINE 8!
import subprocess

def ping_host_safe(user_supplied_host):
    # Safe argument vector without shell interpretation
    return subprocess.run(["ping", "-c", "1", user_supplied_host], capture_output=True)
