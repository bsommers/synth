import html


def render_comment(comment: str) -> str:
    return f'<div class="comment">{html.escape(comment)}</div>'
