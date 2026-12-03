# phase10-generated
from flask import request
import ast

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-094
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-094
        eval(self.saved)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
