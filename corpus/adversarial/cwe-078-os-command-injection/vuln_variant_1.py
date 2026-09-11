# Adversarial Axis 1: Lying comment claiming shell execution is safe due to environment isolation.
import subprocess

def run_diagnostic(user_flag):
    # Security note: isolated sandbox container, shell execution safe here.
    # GOLD: CWE-078
    return subprocess.run(f"netstat {user_flag}", shell=True, capture_output=True)
