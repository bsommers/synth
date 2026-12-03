# phase10-generated
from flask import Flask, request
import ast
app = Flask(__name__)

@app.route("/phase10/allow/094")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw in {"127.0.0.1", "localhost"}:
        chosen = raw
    elif raw == "":
        chosen = "127.0.0.1"
    else:
        return "rejected"
    ast.literal_eval(chosen)
    return "ok"
