from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ...database import get_session
from .dao import Product
from .product_services import ProductService
from .dto import ProductCreateDTO

router = APIRouter()
service = ProductService()

@router.post("/add-product")
async def add_product(dto: ProductCreateDTO, session: AsyncSession = Depends(get_session)):
    return await service.create_product(session, dto)

@router.get("/")
async def get_products(session: AsyncSession = Depends(get_session)):
    return await service.get_products(session)

@router.post("/bulk")
async def add_products_bulk(dtos: list[ProductCreateDTO], session: AsyncSession = Depends(get_session)):
    # Convert DTOs to Product models
    products = [Product(**dto.dict()) for dto in dtos]

    # Add all at once
    session.add_all(products)
    await session.commit()

    # Refresh to get IDs
    for prod in products:
        await session.refresh(prod)

    return products
