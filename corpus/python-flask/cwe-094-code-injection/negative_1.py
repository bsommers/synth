from flask import Flask, request
import ast
app = Flask(__name__)

@app.route("/safe_calc")
def safe_calc():
    expr = request.args.get("expr", "1+1")
    try:
        return str(ast.literal_eval(expr))
    except Exception:
        return "invalid"
