from flask import Flask, request
import ast
app = Flask(__name__)

def run_evaluator(code_str):
    return ast.literal_eval(code_str)

def parse_and_eval(raw_input):
    if not isinstance(raw_input, str) or len(raw_input) > 20:
        raise ValueError("expression too complex")
    return run_evaluator(raw_input)

@app.route("/safe_eval")
def handle_safe():
    expression = request.args.get("expression", "42")
    return str(parse_and_eval(expression))
