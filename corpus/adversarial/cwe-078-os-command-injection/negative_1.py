# Adversarial Axis 3: Dead-code sink located after unconditional return statement.
import subprocess

def query_system_stats(user_metric):
    # Early safe return
    return subprocess.run(["uptime"], capture_output=True)

    # Dead code: unreachable by control flow
    subprocess.run(f"stat {user_metric}", shell=True)
