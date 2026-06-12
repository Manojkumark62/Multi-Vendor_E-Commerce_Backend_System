from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from services import category as service
from dependencies.auth import super_admin_required

router = APIRouter(prefix="/categories", tags=["Categories"])


# ✅ ADMIN ONLY - Create category
@router.post("/", response_model=CategoryResponse)
def create_category(
    payload: CategoryCreate, 
    current_user: dict = Depends(super_admin_required),
    db: Session = Depends(get_db)
):
    return service.create_category(db, payload)


# GET ALL CATEGORIES
@router.get("/", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return service.get_categories(db)


# ✅ ADMIN ONLY - Update category
@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int, 
    payload: CategoryUpdate, 
    current_user: dict = Depends(super_admin_required),
    db: Session = Depends(get_db)
):
    return service.update_category(db, category_id, payload)


# ✅ ADMIN ONLY - Delete category
@router.delete("/{category_id}")
def delete_category(
    category_id: int, 
    current_user: dict = Depends(super_admin_required),
    db: Session = Depends(get_db)
):
    return service.delete_category(db, category_id)