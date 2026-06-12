from typing import Optional
from pydantic import BaseModel

class ProductCreate(BaseModel):
    product_name: str
    description: str
    category_id: int
    price: float
    quantity: int
    vendor_id: int


class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    category_id: Optional[int] = None
    vendor_id: Optional[int] = None
    status: Optional[bool] = None