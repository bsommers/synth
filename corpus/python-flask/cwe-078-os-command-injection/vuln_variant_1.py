from flask import Flask, request
import os
app = Flask(__name__)

@app.route("/ping")
def ping_host():
    host = request.args.get("host", "127.0.0.1")
    # GOLD: CWE-078
    return str(os.system("ping -c 1 " + host))
