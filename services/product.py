from fastapi import HTTPException
from models.product import Product
from models.vendor import Vendor

def add_product(db, payload):

    vendor = db.query(Vendor).filter(
        Vendor.id == payload.vendor_id
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    product = Product(
        product_name=payload.product_name,
        description=payload.description,
        category_id=payload.category_id,
        price=payload.price,
        quantity=payload.quantity,
        vendor_id=payload.vendor_id
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return {
        "success": True,
        "message": "Product created successfully",
        "data": {
            "id": product.id,
            "product_name": product.product_name,
            "description": product.description,
            "category_id": product.category_id,
            "price": float(product.price),
            "quantity": product.quantity,
            "vendor_id": product.vendor_id,
            "status": "Active"
        }
    }

def update_product(db, product_id, payload):
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    update_data = payload.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return {"success": True, "message": "Product updated successfully"}

def delete_product(db, product_id):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)

    db.commit()

    return {
        "success": True,
        "message": "Product deleted successfully"
    }

def get_product_by_id(db, product_id):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "success": True,
        "data": {
            "id": product.id,
            "product_name": product.product_name,
            "description": product.description,
            "category": product.category,
            "price": float(product.price),
            "quantity": product.quantity,
            "vendor_id": product.vendor_id,
            "status": "Active" if product.status else "Inactive"
        }
    }

def get_all_products(db):

    products = db.query(Product).all()

    result = []

    for product in products:
        result.append({
            "id": product.id,
            "product_name": product.product_name,
            "description": product.description,
            "category": product.category,
            "price": float(product.price),
            "quantity": product.quantity,
            "vendor_id": product.vendor_id,
            "status": "Active" if product.status else "Inactive"
        })

    return {
        "success": True,
        "count": len(result),
        "data": result
    }