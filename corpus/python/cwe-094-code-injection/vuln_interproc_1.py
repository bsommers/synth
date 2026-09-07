"""Inter-procedural: the tainted expression crosses two function boundaries before the sink."""


def handle_calculation_request(request):
    # SOURCE: CWE-094
    expression = request["query"]["expr"]
    return _compute(expression)


def _compute(expression):
    return _evaluate(expression.strip())


def _evaluate(expression):
    # GOLD: CWE-094
    return eval(expression)
