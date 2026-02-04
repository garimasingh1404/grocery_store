from sqlalchemy.ext.asyncio import AsyncSession
from .product_repository import ProductRepository
from .dto import ProductCreateDTO

class ProductService:

    def __init__(self):
        self.repo = ProductRepository()

    async def create_product(self, session: AsyncSession, dto: ProductCreateDTO):
        if dto.price <= 0:
            raise Exception("Price must be greater than 0")

        if dto.stock < 0:
            raise Exception("Stock cannot be negative")

        return await self.repo.add_product(session, dto)

    async def get_products(self, session: AsyncSession):
        return await self.repo.fetch_products(session)


