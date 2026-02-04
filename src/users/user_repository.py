from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from . import dao
from . import dto


class UserRepository:

    async def add_user(self, session: AsyncSession, dto: dto.UserCreateDTO):
        user = dao.User(
            customer_name=dto.customer_name,
            mobile_number=dto.mobile_number,
            address=dto.address,
            order_details=dto.user_details
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user

    async def fetch_user(self, session: AsyncSession):
        statement = select(dao.User)
        result = await session.execute(statement)
        return result.scalars().all()
