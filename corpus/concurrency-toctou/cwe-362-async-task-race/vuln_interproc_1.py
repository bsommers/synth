import asyncio
from typing import Dict


class AsyncInventory:
    def __init__(self) -> None:
        self.stock: Dict[str, int] = {}

    def _apply_deduction(self, item_id: str, quantity: int) -> None:
        # GOLD: CWE-362
        self.stock[item_id] -= quantity

    async def reserve_item(self, item_id: str, quantity: int) -> bool:
        # SOURCE: CWE-362
        available = self.stock.get(item_id, 0)
        if available >= quantity:
            await asyncio.sleep(0)
            self._apply_deduction(item_id, quantity)
            return True
        return False
