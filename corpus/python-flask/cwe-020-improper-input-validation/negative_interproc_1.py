from flask import Flask, request
import socket
app = Flask(__name__)

def perform_connect(p):
    return socket.create_connection(("127.0.0.1", p)).close()

def guard_and_connect(raw_p):
    p = int(raw_p)
    if not (1024 <= p <= 65535):
        raise ValueError("forbidden port")
    return perform_connect(p)

@app.route("/safe_interproc")
def entry():
    raw_port = request.args.get("port", "8080")
    return guard_and_connect(raw_port) or "ok"
