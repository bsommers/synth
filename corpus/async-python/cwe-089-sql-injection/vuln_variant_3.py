import asyncio


async def stream_ids(id_list):
    for item in id_list:
        yield item


async def query_streamed_users(conn, id_list):
    cursor = await conn.cursor()
    results = []
    async for uid in stream_ids(id_list):
        # GOLD: CWE-089
        await cursor.execute(f"SELECT * FROM profiles WHERE user_id = '{uid}'")
        results.append(await cursor.fetchall())
    return results
