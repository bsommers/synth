# phase10-generated
from flask import request
import html
import markupsafe

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        page = "<div>" + html.escape(self.saved) + "</div>"
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
