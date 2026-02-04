from datetime import datetime
from sqlalchemy import Column, DateTime
from sqlmodel import SQLModel, Field, select
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession


class Product(SQLModel, table=True):

    __tablename__ = "products"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    price: float
    stock: int
    
    created_by: Optional[str]
    modified_by: Optional[str]
    
    is_active: bool = Field(default=True)
    created_on: datetime = Field(default_factory=datetime.utcnow)
    modified_on: Optional[datetime] = Field(
        sa_column=Column(
            "modified_on",
            DateTime,
            default=datetime.utcnow,
            onupdate=datetime.utcnow,
        )
    )

    class Config:
        orm_mode = True