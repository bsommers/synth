# phase10-generated
from flask import request
import os
import shlex
import subprocess

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        self.saved = request.args.get("q", "")
    def run(self):
        if self.saved not in {"127.0.0.1", "localhost"}:
            return None
        status = os.system("ping -c 1 " + shlex.quote(self.saved))
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
