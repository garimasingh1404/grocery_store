from . import user_repository
from sqlalchemy.ext.asyncio import AsyncSession
from .dto import UserCreateDTO

class UserService:

    def __init__(self):
        self.repo = user_repository.UserRepository()

    async def create_user(self, session: AsyncSession, dto: UserCreateDTO):

        # Basic validations (same style as product)
        if len(dto.customer_name.strip()) == 0:
            raise Exception("Customer name cannot be empty")

        if len(dto.mobile_number.strip()) != 10:
            raise Exception("Mobile number must be 10 digits")

        if len(dto.address.strip()) == 0:
            raise Exception("Address cannot be empty")

        return await self.repo.add_user(session, dto)

    async def get_user(self, session: AsyncSession):
        return await self.repo.fetch_user(session)
