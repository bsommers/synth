import asyncio


async def find_user(conn, user_id):
    cursor = await conn.cursor()
    # GOLD: CWE-089
    await cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return await cursor.fetchall()
