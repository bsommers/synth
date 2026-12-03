# phase10-generated
from flask import request
import json
import marshal
import pickle

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        json.loads(self.saved)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
