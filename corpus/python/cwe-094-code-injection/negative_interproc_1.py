"""Path-sanitized: the expression is validated against a strict grammar one function before the sink.

The flow reaches eval, but only for input proven to contain digits, spaces and arithmetic
operators — no identifiers, no calls, no attribute access.
"""
import re

_ARITHMETIC_ONLY = re.compile(r"^[0-9+\-*/() .]+$")


def handle_calculation_request(request):
    expression = request["query"]["expr"]
    return _validate_and_compute(expression)


def _validate_and_compute(expression):
    if not _ARITHMETIC_ONLY.match(expression):  # sanitizer: rejects anything nameable or callable
        raise ValueError("only arithmetic expressions are permitted")
    return _evaluate(expression)


def _evaluate(expression):
    return eval(expression)
