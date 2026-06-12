from fastapi import APIRouter, Depends  # Fixed: proper spacing
from sqlalchemy.orm import Session
from database import get_db
from dependencies.auth import vendor_required
from schemas.vendor import VendorCreateSchema, VendorUpdateSchema  # Fixed: single line
from services.vendor import create_vendor_profile, update_vendor_profile, get_vendor_profile, vendor_dashboard  # Fixed: single line

router = APIRouter(prefix="/vendors", tags=["Vendor Management"])  # Fixed: proper spacing

@router.post("/profile")
def create_vendor(payload: VendorCreateSchema, current_user: dict = Depends(vendor_required), db: Session = Depends(get_db)):
    return create_vendor_profile(db, current_user, payload.business_name, payload.gst_number, payload.contact_number, payload.address)  # Fixed: moved to next line

@router.put("/profile")
def update_vendor(payload: VendorUpdateSchema, current_user: dict = Depends(vendor_required), db: Session = Depends(get_db)):
    return update_vendor_profile(db, current_user, payload.business_name, payload.gst_number, payload.contact_number, payload.address)  # Fixed: moved to next line

@router.get("/profile")
def view_vendor(current_user: dict = Depends(vendor_required), db: Session = Depends(get_db)):
    return get_vendor_profile(db, current_user)  # Fixed: moved to next line

@router.get("/dashboard")
def dashboard(current_user: dict = Depends(vendor_required), db: Session = Depends(get_db)):
    return vendor_dashboard(db, current_user)  # Fixed: moved to next line