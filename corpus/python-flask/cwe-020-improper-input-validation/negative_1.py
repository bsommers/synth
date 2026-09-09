from flask import Flask, request
import re
app = Flask(__name__)

ALLOWED = {"status", "metrics", "health"}

@app.route("/check")
def safe_check():
    target = request.args.get("target", "")
    if target in ALLOWED:
        return f"safe: {target}"
    return "rejected"
