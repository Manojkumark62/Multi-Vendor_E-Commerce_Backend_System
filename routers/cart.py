from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
import services.cart as service
from schemas.cart import CartItemCreate, CartItemUpdate, CartResponse
from dependencies.auth import get_current_user, customer_required

router = APIRouter(prefix="/cart", tags=["Cart"])


# ✅ CUSTOMER ONLY - Add to cart
@router.post("/", response_model=CartResponse)
def add_cart(
    payload: CartItemCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(customer_required)
):
    return service.add_to_cart(db, payload, current_user)


# GET CART (WITH PRODUCT DETAILS)
@router.get("/", response_model=CartResponse)
def view_cart(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return service.get_cart(db, current_user)


# ✅ CUSTOMER ONLY - Update cart item
@router.put("/item/{item_id}")
def update_item(
    item_id: int,
    payload: CartItemUpdate,
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.update_cart_item(db, item_id, payload)


# ✅ CUSTOMER ONLY - Delete cart item
@router.delete("/item/{item_id}")
def delete_item(
    item_id: int,
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.delete_cart_item(db, item_id)