import asyncio
import html


async def send_response(writer: asyncio.StreamWriter, username: str):
    safe_name = html.escape(username)
    body = f"<html><body>Hello {safe_name}</body></html>"
    writer.write(body.encode())
    await writer.drain()
