from pydantic import BaseModel, Field
from typing import List


class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1


class CartItemUpdate(BaseModel):
    quantity: int


class ProductOut(BaseModel):
    id: int
    name: str = Field(alias="product_name")
    price: float

    class Config:
        from_attributes = True
        populate_by_name = True


class CartItemOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: ProductOut

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    id: int
    user_id: int
    items: List[CartItemOut]

    class Config:
        from_attributes = True