import asyncio


async def send_response(writer: asyncio.StreamWriter, username: str):
    # GOLD: CWE-079
    body = f"<html><body>Hello {username}</body></html>"
    writer.write(body.encode())
    await writer.drain()
