# phase10-generated
from flask import request
import ast

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    ast.literal_eval(acc)
    return acc
