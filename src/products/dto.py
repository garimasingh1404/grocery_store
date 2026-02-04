from pydantic import BaseModel
from typing import List

class ProductCreateDTO(BaseModel):
    name: str
    price: float
    stock: int


class BulkProductCreateDTO(BaseModel):
    products: List[ProductCreateDTO]

