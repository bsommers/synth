"""Path-sanitized: the untrusted name is HTML-escaped before being sent to the writer."""
import asyncio
import html


async def handle_greet_request(writer, request):
    name = request["query"]["name"]
    return await _escape_and_dispatch(writer, name)


async def _escape_and_dispatch(writer, name):
    safe_name = html.escape(name)  # sanitizer: encodes HTML entities
    content = f"<h1>Hello, {safe_name}!</h1>"
    return await _emit_html(writer, content)


async def _emit_html(writer, payload):
    writer.write(payload.encode())
    await writer.drain()
