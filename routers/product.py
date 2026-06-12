from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from dependencies.auth import get_current_user, vendor_required, super_admin_required
from schemas.product import ProductCreate, ProductUpdate  # Fixed: single line
from services.product import add_product, update_product, delete_product, get_product_by_id, get_all_products  # Fixed: single line

router = APIRouter(prefix="/products", tags=["Product Management"])  # Fixed: proper spacing

# ✅ VENDOR ONLY - Create product
@router.post("/")
def create_product(
    payload: ProductCreate, 
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db)
):
    return add_product(db, payload)  # Fixed: moved to next line

# ✅ VENDOR ONLY - Update product
@router.put("/{product_id}")
def update_product_route(
    product_id: int, 
    payload: ProductUpdate, 
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db)
):
    return update_product(db, product_id, payload)  # Fixed: moved to next line

# ✅ VENDOR ONLY - Delete product
@router.delete("/{product_id}")
def delete_product_route(
    product_id: int, 
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db)
):
    return delete_product(db, product_id)  # Fixed: moved to next line

# 🔓 PUBLIC - Get product by ID
@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    return get_product_by_id(db, product_id)  # Fixed: moved to next line

# 🔓 PUBLIC - Get all products
@router.get("/")
def get_products(db: Session = Depends(get_db)):
    return get_all_products(db)  # Fixed: moved to next line