"""Asynchronous worker module. Receives query parameter and executes on database."""
import asyncio


async def execute_db_query(conn, query):
    cursor = await conn.cursor()
    # GOLD: CWE-089
    await cursor.execute(query)
    return await cursor.fetchall()
