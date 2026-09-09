import html

def handle_render(raw_username: str) -> str:
    # Sanitizer Guard: Contextual HTML entity escaping
    safe_name = html.escape(raw_username, quote=True)
    # Dangerous sink: raw HTML string composition
    return f"<div>Welcome, {safe_name}!</div>"
