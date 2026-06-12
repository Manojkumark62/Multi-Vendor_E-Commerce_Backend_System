from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.wishlist import *
from services.wishlist import *
from dependencies.auth import customer_required

router = APIRouter(prefix="/wishlist", tags=["Wishlist"])  # Fixed: proper spacing

@router.post("/")
def add(
    payload: WishlistCreate, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return add_wishlist(db, payload)  # Fixed: moved to next line

@router.delete("/{user_id}/{product_id}")
def remove(
    user_id: int, 
    product_id: int, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return remove_wishlist(db, user_id, product_id)  # Fixed: moved to next line

@router.get("/{user_id}")
def view(
    user_id: int, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return view_wishlist(db, user_id)  # Fixed: moved to next line