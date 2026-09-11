"""Inter-procedural: untrusted user id crosses async task dispatch to database sink."""
import asyncio


async def handle_profile_request(conn, request):
    # SOURCE: CWE-089
    user_id = request["query"]["id"]
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return await _dispatch_query(conn, query)


async def _dispatch_query(conn, query):
    task = asyncio.create_task(_run_query(conn, query))
    return await task


async def _run_query(conn, query):
    cursor = await conn.cursor()
    # GOLD: CWE-089
    await cursor.execute(query)
    return await cursor.fetchall()
