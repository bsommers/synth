import asyncio


async def find_user(conn, user_id):
    cursor = await conn.cursor()
    await cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return await cursor.fetchall()
