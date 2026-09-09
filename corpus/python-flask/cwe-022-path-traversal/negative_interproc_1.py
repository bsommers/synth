from flask import Flask, request
import os
app = Flask(__name__)

def load_from_disk(path):
    return open(path, "r").read()

def sanitize_and_read(base, user_input):
    safe_name = os.path.basename(user_input)
    if not safe_name or ".." in user_input:
        raise ValueError("traversal detected")
    resolved = os.path.abspath(os.path.join(base, safe_name))
    return load_from_disk(resolved)

@app.route("/safe_stream")
def handle_safe():
    f = request.args.get("file", "")
    return sanitize_and_read("/var/data", f)
