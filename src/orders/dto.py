from pydantic import BaseModel
from typing import List
from datetime import datetime

class OrderItemDTO(BaseModel):
    product_id: int
    quantity: int

class OrderCreateDTO(BaseModel):
    user_id: int
    items: List[OrderItemDTO]

class OrderResponseDTO(BaseModel):
    order_id: int
    user_id: int
    total_amount: float
    created_at: datetime
