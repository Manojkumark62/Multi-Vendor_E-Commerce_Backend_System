# routers/inventory.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.inventory import StockInSchema, StockOutSchema
import services.inventory as service
from dependencies.auth import vendor_required, super_admin_required

router = APIRouter(prefix="/inventory", tags=["Inventory"])


# ✅ VENDOR ONLY - Stock in
@router.post("/stock-in")
def stock_in(
    payload: StockInSchema, 
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db)
):
    return service.stock_in(db, payload)


# ✅ VENDOR ONLY - Stock out
@router.post("/stock-out")
def stock_out(
    payload: StockOutSchema, 
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db)
):
    return service.stock_out(db, payload)


# ✅ VENDOR/ADMIN ONLY - Low stock alert
@router.get("/low-stock")
def low_stock(
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db), 
    threshold: int = 5
):
    return service.low_stock_alert(db, threshold)