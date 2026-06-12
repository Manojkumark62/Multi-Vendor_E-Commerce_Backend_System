from fastapi import HTTPException,status
from models.vendor import Vendor
from models.user import User

def create_vendor_profile(db, current_user, business_name, gst_number, contact_number, address):
    existing_vendor = db.query(Vendor).filter(Vendor.user_id == current_user["user_id"]).first()  # Fixed: changed 'id' to 'user_id' to match JWT token
    if existing_vendor:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Vendor profile already exists")  # Fixed: single line
    existing_gst = db.query(Vendor).filter(Vendor.gst_number == gst_number).first()
    if existing_gst:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="GST number already exists")  # Fixed: single line
    vendor = Vendor(user_id=current_user["user_id"], business_name=business_name, gst_number=gst_number, contact_number=contact_number, address=address, status=True)  # Fixed: changed 'id' to 'user_id' to match JWT token
    db.add(vendor)
    db.commit()
    db.refresh(vendor)
    return {"success": True, "message": "Vendor profile created successfully", "data": vendor}  # Fixed: single line

def update_vendor_profile(db, current_user, business_name, gst_number, contact_number, address):
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user["user_id"]).first()  # Fixed: changed 'id' to 'user_id' to match JWT token
    if not vendor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vendor profile not found")  # Fixed: single line
    vendor.business_name = business_name
    vendor.gst_number = gst_number
    vendor.contact_number = contact_number
    vendor.address = address
    db.commit()
    db.refresh(vendor)
    return {"success": True, "message": "Vendor profile updated successfully", "data": vendor}  # Fixed: single line

def get_vendor_profile(db, current_user):
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user["user_id"]).first()  # Fixed: changed 'id' to 'user_id' to match JWT token
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    return vendor

def vendor_dashboard(db, current_user):
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user["user_id"]).first()  # Fixed: changed 'id' to 'user_id' to match JWT token
    if not vendor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vendor profile not found")  # Fixed: single line
    return {"success": True, "vendor_id": vendor.id, "business_name": vendor.business_name, "gst_number": vendor.gst_number, "contact_number": vendor.contact_number, "address": vendor.address, "status": "Active" if vendor.status else "Inactive"}  # Fixed: single line