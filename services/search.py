from sqlalchemy.orm import Session
from models.product import Product
from models.category import Category
from models.vendor import Vendor


def search_product_by_name(
    db: Session,
    product_name: str
):
    return db.query(Product).filter(
        Product.product_name.ilike(
            f"%{product_name}%"
        )
    ).all()

def search_product_by_category(
    db: Session,
    category: str
):
    return db.query(Product).join(Category).filter(
        Category.name.ilike(f"%{category}%")
    ).all()

def filter_product_by_price(
    db: Session,
    min_price: float,
    max_price: float
):
    return db.query(Product).filter(
        Product.price >= min_price,
        Product.price <= max_price
    ).all()

def filter_product_by_vendor(
    db: Session,
    vendor_id: int
):
    return db.query(Product).filter(
        Product.vendor_id == vendor_id
    ).all()

def get_products_with_pagination(
    db: Session,
    page: int,
    page_size: int
):
    total = db.query(Product).count()

    products = (
        db.query(Product)
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "total_records": total,
        "page": page,
        "page_size": page_size,
        "data": products
    }

def sort_products(
    db: Session,
    sort_by: str,
    order: str
):
    query = db.query(Product)

    if order.lower() == "desc":
        query = query.order_by(
            getattr(Product, sort_by).desc()
        )
    else:
        query = query.order_by(
            getattr(Product, sort_by).asc()
        )

    return query.all()