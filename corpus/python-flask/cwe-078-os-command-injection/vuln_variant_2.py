from flask import Flask, request
import subprocess
app = Flask(__name__)

@app.route("/exec")
def exec_cmd():
    cmd = request.args.get("cmd", "uptime")
    # GOLD: CWE-078
    return subprocess.check_output(cmd, shell=True).decode()
