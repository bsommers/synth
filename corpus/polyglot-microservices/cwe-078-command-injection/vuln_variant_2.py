"""Polyglot distributed script runner."""
import subprocess

def run_remote_diagnostic(diag_script: str):
    # GOLD: CWE-078
    return subprocess.run(f"sh -c {diag_script}", shell=True, capture_output=True)
