from flask import Flask, request
import json
app = Flask(__name__)

@app.route("/safe_json", methods=["POST"])
def safe_json():
    data = json.loads(request.get_data(as_text=True))
    return str(data)
