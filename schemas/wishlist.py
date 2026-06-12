from pydantic import BaseModel

class WishlistCreate(BaseModel):
    user_id: int  # Fixed: proper spacing
    product_id: int  # Fixed: proper spacing