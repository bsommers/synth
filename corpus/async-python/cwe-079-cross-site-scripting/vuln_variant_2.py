import asyncio


async def render_user_page(user_input: str) -> str:
    # GOLD: CWE-079
    return f"<div class='profile'>{user_input}</div>"


async def handle_profile_display(user_input: str):
    task = asyncio.create_task(render_user_page(user_input))
    return await task
