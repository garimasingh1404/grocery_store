from sqlalchemy.ext.asyncio import AsyncSession
from .dao import OrderDAO
from .dto import OrderCreateDTO

class OrderService:

    def __init__(self):
        self.dao = OrderDAO()

    async def place_order(self, session: AsyncSession, dto: OrderCreateDTO):
        return await self.dao.create_order(
            session,
            dto.user_id,
            dto.items
        )
