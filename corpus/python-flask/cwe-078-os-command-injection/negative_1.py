from flask import Flask, request
import subprocess
import ipaddress
app = Flask(__name__)

@app.route("/safe_ping")
def safe_ping():
    host = request.args.get("host", "127.0.0.1")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        return "invalid ip"
    return subprocess.check_output(["ping", "-c", "1", host]).decode()
