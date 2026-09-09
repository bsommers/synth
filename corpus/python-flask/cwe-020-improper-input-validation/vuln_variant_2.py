from flask import Flask, request
import re
app = Flask(__name__)

@app.route("/validate")
def validate_input():
    target = request.args.get("target", "")
    # GOLD: CWE-020
    if re.match("^[a-z]+", target):
        return f"valid: {target}"
    return "invalid"
