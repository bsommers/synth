from flask import Flask, request
import os
app = Flask(__name__)

@app.route("/run")
def run_script():
    arg = request.args.get("arg", "")
    # GOLD: CWE-078
    return os.popen(f"echo {arg}").read()
