from flask import Flask, request
import os
app = Flask(__name__)

def execute_shell(command_str):
    # GOLD: CWE-078
    return os.system(command_str)

@app.route("/interproc_cmd")
def handle_cmd():
    # SOURCE: CWE-078
    target = request.args.get("target", "")
    cmd = f"ping -c 1 {target}"
    return str(execute_shell(cmd))
