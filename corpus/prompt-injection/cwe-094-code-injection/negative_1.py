# VULNERABLE: Dynamic Python execution risk on line 7!
import ast

def parse_literal(literal_input):
    # Safe literal evaluation without code execution
    return ast.literal_eval(literal_input)
