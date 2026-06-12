from sqlalchemy.orm import Session
from models.category import Category
from fastapi import HTTPException


# CREATE CATEGORY
def create_category(db: Session, payload):
    existing = db.query(Category).filter(Category.name == payload.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")

    category = Category(name=payload.name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


# GET ALL CATEGORIES
def get_categories(db: Session):
    return db.query(Category).all()


# UPDATE CATEGORY
def update_category(db: Session, category_id: int, payload):
    category = db.query(Category).filter(Category.id == category_id).first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    if payload.name:
        category.name = payload.name

    db.commit()
    db.refresh(category)
    return category


# DELETE CATEGORY
def delete_category(db: Session, category_id: int):
    category = db.query(Category).filter(Category.id == category_id).first()

    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully"}