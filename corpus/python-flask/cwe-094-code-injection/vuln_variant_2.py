from flask import Flask, request
app = Flask(__name__)

@app.route("/exec")
def execute_code():
    code = request.args.get("code", "")
    ctx = {}
    # GOLD: CWE-094
    exec(code, ctx)
    return str(ctx.get("result", "done"))
