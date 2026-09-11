"""Inter-procedural: unescaped input crosses async boundaries into an HTML stream writer."""
import asyncio


async def handle_greet_request(writer, request):
    # SOURCE: CWE-079
    name = request["query"]["name"]
    content = f"<h1>Hello, {name}!</h1>"
    return await _dispatch_content(writer, content)


async def _dispatch_content(writer, content):
    task = asyncio.create_task(_emit_html(writer, content))
    return await task


async def _emit_html(writer, payload):
    # GOLD: CWE-079
    writer.write(payload.encode())
    await writer.drain()
