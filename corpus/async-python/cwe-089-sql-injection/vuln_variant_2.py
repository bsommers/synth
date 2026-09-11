import asyncio


async def _fetch_user(conn, username):
    cursor = await conn.cursor()
    # GOLD: CWE-089
    await cursor.execute(f"SELECT * FROM accounts WHERE username = '{username}'")
    return await cursor.fetchall()


async def fetch_users_concurrently(conn, user1, user2):
    return await asyncio.gather(
        _fetch_user(conn, user1),
        _fetch_user(conn, user2),
    )
