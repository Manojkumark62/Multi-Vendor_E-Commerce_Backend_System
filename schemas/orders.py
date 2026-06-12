from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


# ORDER STATUS
class OrderStatus:
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    PACKED = "Packed"
    SHIPPED = "Shipped"
    DELIVERED = "Delivered"
    CANCELLED = "Cancelled"


# CREATE ORDER
class OrderCreate(BaseModel):
    user_id: int


# ORDER ITEM RESPONSE
class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    price: float

    class Config:
        from_attributes = True


# ORDER RESPONSE
class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: str
    total_amount: float
    created_at: datetime
    items: List[OrderItemResponse] = []

    class Config:
        from_attributes = True