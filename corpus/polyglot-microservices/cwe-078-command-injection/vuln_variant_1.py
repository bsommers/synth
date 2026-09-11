"""Polyglot distributed command injection via RPC dispatch."""
import subprocess

def handle_distributed_task(task_payload: dict):
    cmd_arg = task_payload.get("target_host", "127.0.0.1")
    # GOLD: CWE-078
    return subprocess.run(f"ping -c 1 {cmd_arg}", shell=True, capture_output=True)
