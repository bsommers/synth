"""Template module. The sink lives here, one module away from the untrusted source."""


def render_profile(display_name):
    # GOLD: CWE-079
    return f"<html><body><h1>Welcome, {display_name}</h1></body></html>"
