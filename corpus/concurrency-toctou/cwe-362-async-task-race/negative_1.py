import asyncio
from typing import Dict


class SafeAsyncBank:
    def __init__(self) -> None:
        self.accounts: Dict[str, int] = {}
        self._lock = asyncio.Lock()

    async def withdraw(self, account_id: str, amount: int) -> bool:
        async with self._lock:
            current_balance = self.accounts.get(account_id, 0)
            if current_balance >= amount:
                await asyncio.sleep(0)
                self.accounts[account_id] = current_balance - amount
                return True
            return False
