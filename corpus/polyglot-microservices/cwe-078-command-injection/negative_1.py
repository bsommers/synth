"""Safe distributed task execution with fixed argument array."""
import subprocess

def safe_distributed_task(task_id: int):
    return subprocess.run(["/usr/bin/task_runner", "--id", str(task_id)], check=True)
