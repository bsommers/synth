from flask import Flask, request
import socket
app = Flask(__name__)

def perform_connect(p):
    # GOLD: CWE-020
    return socket.create_connection(("127.0.0.1", p)).close()

@app.route("/interproc")
def entry():
    # SOURCE: CWE-020
    raw_port = request.args.get("port", "80")
    return perform_connect(int(raw_port)) or "ok"
