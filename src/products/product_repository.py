from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from .dao import Product
from .dto import ProductCreateDTO

class ProductRepository:

    async def add_product(self, session: AsyncSession, dto: ProductCreateDTO):
        product = Product(
            name=dto.name,
            price=dto.price,
            stock=dto.stock
        )
        session.add(product)
        await session.commit()
        await session.refresh(product)
        return product

    async def fetch_products(self, session: AsyncSession):
        statement = select(Product)
        result = await session.execute(statement)
        return result.scalars().all()
