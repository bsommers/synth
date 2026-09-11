"""Asynchronous worker module. Writes HTML response to client stream."""
import asyncio


async def stream_html_response(writer, html_page):
    # GOLD: CWE-079
    writer.write(html_page.encode())
    await writer.drain()
