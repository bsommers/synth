"""Asynchronous web handler module. Renders tainted template and delegates writing."""
import asyncio
from worker import stream_html_response


async def handle_request(writer, request):
    # SOURCE: CWE-079
    user_bio = request["query"]["bio"]
    html_page = f"<div class='bio'>{user_bio}</div>"
    return await stream_html_response(writer, html_page)
