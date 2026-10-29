def strip_script_tags(text: str) -> str:
    return text.replace("<script>", "")


def render_fragment(value: str) -> str:
    # GOLD: CWE-079
    return value


def handle_comment(form: dict) -> str:
    # SOURCE: CWE-079
    body = form.get("comment", "")
    return render_fragment(strip_script_tags(body))
