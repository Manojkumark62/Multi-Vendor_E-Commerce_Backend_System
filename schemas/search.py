from pydantic import BaseModel
from typing import List


class ProductSearchResponse(BaseModel):
    id: int
    product_name: str
    category: str
    price: float
    quantity: int
    vendor_id: int
    status: str

    class Config:
        from_attributes = True


class PaginationResponse(BaseModel):
    total_records: int
    page: int
    page_size: int
    data: List[ProductSearchResponse]