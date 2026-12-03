# phase10-generated
from flask import request
import html
import markupsafe

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-079
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-079
        page = "<div>" + self.saved + "</div>"
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
