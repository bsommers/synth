import asyncio


async def stream_user_comments(comments):
    for c in comments:
        yield c


async def render_comments(writer: asyncio.StreamWriter, comments):
    async for comment in stream_user_comments(comments):
        # GOLD: CWE-079
        fragment = f"<p>Comment: {comment}</p>"
        writer.write(fragment.encode())
        await writer.drain()
