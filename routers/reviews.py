from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.review import *
from services.review import *
from dependencies.auth import customer_required, get_current_user

router = APIRouter(prefix="/reviews", tags=["Reviews"])  # Fixed: proper spacing

@router.post("/")
def create_review(
    payload: ReviewCreate, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return add_review(db, payload)  # Fixed: moved to next line

@router.put("/{review_id}")
def edit_review(
    review_id: int, 
    payload: ReviewUpdate, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return update_review(db, review_id, payload)  # Fixed: moved to next line

@router.delete("/{review_id}")
def remove_review(
    review_id: int, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return delete_review(db, review_id)  # Fixed: moved to next line

@router.get("/rating/{product_id}")
def rating(product_id: int, db: Session = Depends(get_db)):
    return product_rating(db, product_id)  # Fixed: moved to next line