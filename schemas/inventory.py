# schemas/inventory.py

from pydantic import BaseModel

class StockInSchema(BaseModel):
    product_id: int
    quantity: int


class StockOutSchema(BaseModel):
    product_id: int
    quantity: int