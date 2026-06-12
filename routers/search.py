from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from services.search import (
    search_product_by_name,
    search_product_by_category,
    filter_product_by_price,
    filter_product_by_vendor,
    get_products_with_pagination,
    sort_products
)

router = APIRouter(
    prefix="/search",
    tags=["Search & Filters"]
)

@router.get("/product")
def search_product(
    product_name: str,
    db: Session = Depends(get_db)
):
    return search_product_by_name(
        db,
        product_name
    )

@router.get("/category")
def search_category(
    category: str,
    db: Session = Depends(get_db)
):
    return search_product_by_category(
        db,
        category
    )

@router.get("/price")
def filter_price(
    min_price: float,
    max_price: float,
    db: Session = Depends(get_db)
):
    return filter_product_by_price(
        db,
        min_price,
        max_price
    )

@router.get("/vendor")
def filter_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    return filter_product_by_vendor(
        db,
        vendor_id
    )

@router.get("/pagination")
def pagination(
    page: int = 1,
    page_size: int = 10,
    db: Session = Depends(get_db)
):
    return get_products_with_pagination(
        db,
        page,
        page_size
    )

@router.get("/sorting")
def sorting(
    sort_by: str = "price",
    order: str = "asc",
    db: Session = Depends(get_db)
):
    return sort_products(
        db,
        sort_by,
        order
    )