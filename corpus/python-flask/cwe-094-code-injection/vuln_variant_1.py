from flask import Flask, request
app = Flask(__name__)

@app.route("/calc")
def calculate():
    expr = request.args.get("expr", "1+1")
    # GOLD: CWE-094
    return str(eval(expr))
