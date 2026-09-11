"""Asynchronous request handler module. Composes tainted query and dispatches to worker."""
import asyncio
from worker import execute_db_query


async def handle_profile_request(conn, request):
    # SOURCE: CWE-089
    user_id = request["query"]["id"]
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return await execute_db_query(conn, query)
