from pydantic import BaseModel

class VendorCreateSchema(BaseModel):
    business_name: str  # Fixed: proper spacing
    gst_number: str  # Fixed: proper spacing
    contact_number: str  # Fixed: proper spacing
    address: str  # Fixed: proper spacing

class VendorUpdateSchema(BaseModel):
    business_name: str  # Fixed: proper spacing
    gst_number: str  # Fixed: proper spacing
    contact_number: str  # Fixed: proper spacing
    address: str  # Fixed: proper spacing

class VendorResponseSchema(BaseModel):
    id: int  # Fixed: proper spacing
    user_id: int  # Fixed: proper spacing
    business_name: str  # Fixed: proper spacing
    gst_number: str  # Fixed: proper spacing
    contact_number: str  # Fixed: proper spacing
    address: str  # Fixed: proper spacing
    status: bool  # Fixed: proper spacing

    class Config:
        from_attributes = True