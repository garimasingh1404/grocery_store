from database import get_session
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .user_services import UserService
from .dto import UserCreateDTO

router = APIRouter()
service = UserService()


@router.post("/add-user")
async def add_user(dto: UserCreateDTO, session: AsyncSession = Depends(get_session)):
    print("function called")
    return await service.create_user(session, dto)


@router.get("/")
async def get_user(session: AsyncSession = Depends(get_session)):
    return await service.get_user(session)  