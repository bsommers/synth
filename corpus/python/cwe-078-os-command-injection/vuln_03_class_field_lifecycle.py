# phase10-generated
from flask import request
import os
import shlex
import subprocess

class Worker:
    def __init__(self):
        self.saved = ''
    def store(self):
        # SOURCE: CWE-078
        self.saved = request.args.get("q", "")
    def run(self):
        # GOLD: CWE-078
        status = os.system("ping -c 1 " + self.saved)
        return self.saved

def handle():
    worker = Worker()
    worker.store()
    return worker.run()
