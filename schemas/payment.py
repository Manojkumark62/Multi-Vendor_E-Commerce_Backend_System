from pydantic import BaseModel
from datetime import datetime


class PaymentCreate(BaseModel):
    order_id: int
    amount: float
    method: str


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: float
    method: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True