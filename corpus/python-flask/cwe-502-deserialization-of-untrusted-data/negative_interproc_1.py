from flask import Flask, request
import json
app = Flask(__name__)

def unpack_bytes(raw_str):
    return json.loads(raw_str)

def decode_and_parse(text):
    if not text.startswith("{"):
        raise ValueError("not json")
    return unpack_bytes(text)

@app.route("/safe_pickle")
def handle_safe():
    raw = request.args.get("data", "{}")
    return str(decode_and_parse(raw))
