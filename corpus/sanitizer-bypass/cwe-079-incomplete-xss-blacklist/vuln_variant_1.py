def render_comment(comment: str) -> str:
    cleaned = comment.replace("<script>", "")
    # GOLD: CWE-079
    return f'<div class="comment">{cleaned}</div>'
