# Inter-procedural CWE-338: Caller selects PRNG generator and passes to token generator
import random


def handle_token_request(account_id: str) -> int:
    # SOURCE: CWE-338
    prng = random.Random(account_id)
    return _dispatch_token(prng)


def _dispatch_token(generator) -> int:
    # GOLD: CWE-338
    return generator.randint(100000, 999999)
