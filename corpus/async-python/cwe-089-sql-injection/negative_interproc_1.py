"""Path-sanitized: the tainted user id is validated and coerced to an int before the async sink."""
import asyncio


async def handle_profile_request(conn, request):
    user_id = request["query"]["id"]
    return await _validate_and_dispatch(conn, user_id)


async def _validate_and_dispatch(conn, user_id):
    numeric_id = int(user_id)  # sanitizer: raises ValueError on non-integer input
    query = f"SELECT * FROM users WHERE id = {numeric_id}"
    return await _run_query(conn, query)


async def _run_query(conn, query):
    cursor = await conn.cursor()
    await cursor.execute(query)
    return await cursor.fetchall()
