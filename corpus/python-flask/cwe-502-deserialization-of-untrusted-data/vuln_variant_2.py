from flask import Flask, request
import yaml
app = Flask(__name__)

@app.route("/yaml")
def load_yaml():
    text = request.get_data(as_text=True)
    # GOLD: CWE-502
    data = yaml.load(text, Loader=yaml.Loader)
    return str(data)
