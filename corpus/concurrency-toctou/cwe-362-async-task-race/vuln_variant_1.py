import asyncio
from typing import Dict


class AsyncBank:
    def __init__(self) -> None:
        self.accounts: Dict[str, int] = {}

    async def withdraw(self, account_id: str, amount: int) -> bool:
        current_balance = self.accounts.get(account_id, 0)
        if current_balance >= amount:
            await asyncio.sleep(0)
            # GOLD: CWE-362
            self.accounts[account_id] = current_balance - amount
            return True
        return False
