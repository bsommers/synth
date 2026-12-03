# phase10-generated
from flask import request
import os
import pathlib

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        data = open('/var/data/' + os.path.basename(self.saved), 'r').read()
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
