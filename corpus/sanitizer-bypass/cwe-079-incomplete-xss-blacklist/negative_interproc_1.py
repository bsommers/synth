import html


def escape_fragment(text: str) -> str:
    return html.escape(text)


def render_fragment(value: str) -> str:
    return value


def handle_comment(form: dict) -> str:
    body = form.get("comment", "")
    return render_fragment(escape_fragment(body))
