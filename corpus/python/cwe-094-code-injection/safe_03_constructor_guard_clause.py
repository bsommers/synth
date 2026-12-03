# phase10-generated
from flask import request
import ast

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        ast.literal_eval(self.saved)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
