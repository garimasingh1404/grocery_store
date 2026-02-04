from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ...database import get_session
from .order_services import OrderService
from .dto import OrderCreateDTO

router = APIRouter(prefix="/orders", tags=["Orders"])
service = OrderService()

@router.post("/place-order")
async def place_order(
    dto: OrderCreateDTO,
    session: AsyncSession = Depends(get_session)
):
    return await service.place_order(session, dto)
