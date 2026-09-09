from flask import Flask, request
app = Flask(__name__)

def run_evaluator(code_str):
    # GOLD: CWE-094
    return eval(code_str)

@app.route("/interproc_eval")
def handle_eval():
    # SOURCE: CWE-094
    expression = request.args.get("expression", "2*2")
    return str(run_evaluator(expression))
