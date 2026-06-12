from pydantic import BaseModel

class ReviewCreate(BaseModel):
    user_id: int  # Fixed: proper spacing
    product_id: int  # Fixed: proper spacing
    rating: int  # Fixed: proper spacing
    comment: str  # Fixed: changed 'review' to 'comment' to match model

class ReviewUpdate(BaseModel):
    rating: int  # Fixed: proper spacing
    comment: str  # Fixed: changed 'review' to 'comment' to match model