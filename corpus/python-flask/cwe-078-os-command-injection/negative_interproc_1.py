from flask import Flask, request
import subprocess
import shlex
app = Flask(__name__)

def execute_binary(args_list):
    return subprocess.check_output(args_list).decode()

def validate_and_run(user_target):
    tokens = shlex.split(user_target)
    if len(tokens) != 1 or not tokens[0].isalnum():
        raise ValueError("invalid command")
    return execute_binary(["ping", "-c", "1", tokens[0]])

@app.route("/safe_interproc_cmd")
def safe_handle():
    target = request.args.get("target", "localhost")
    return validate_and_run(target)
