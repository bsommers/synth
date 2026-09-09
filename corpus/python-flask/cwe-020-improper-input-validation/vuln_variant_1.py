from flask import Flask, request
import socket
app = Flask(__name__)

@app.route("/connect")
def connect_target():
    port = int(request.args.get("port", "80"))
    # GOLD: CWE-020
    return socket.create_connection(("127.0.0.1", port)).close() or "connected"
