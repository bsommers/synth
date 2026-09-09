from flask import Flask, request
import pickle
import base64
app = Flask(__name__)

@app.route("/load")
def load_object():
    raw = request.args.get("data", "")
    # GOLD: CWE-502
    obj = pickle.loads(base64.b64decode(raw))
    return str(obj)
