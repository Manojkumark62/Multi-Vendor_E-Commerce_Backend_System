# services/inventory.py

from fastapi import HTTPException
from models.inventory import Inventory
from models.inventory_log import InventoryLog
from models.product import Product


# -------------------------
# STOCK IN (ADD STOCK)
# -------------------------
def stock_in(db, payload):
    product = db.query(Product).filter(Product.id == payload.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    inventory = Inventory(
        product_id=payload.product_id,
        quantity=payload.quantity
    )

    db.add(inventory)
    db.commit()
    db.refresh(inventory)
    return inventory


# -------------------------
# STOCK OUT (REMOVE STOCK)
# -------------------------
def stock_out(db, payload):

    inventory = db.query(Inventory).filter(
        Inventory.product_id == payload.product_id
    ).first()

    if not inventory:
        raise HTTPException(status_code=404, detail="Inventory not found")

    if inventory.quantity < payload.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    inventory.quantity -= payload.quantity

    db.commit()
    db.refresh(inventory)

    return {
        "message": "Stock removed successfully",
        "product_id": inventory.product_id,
        "remaining_stock": inventory.quantity
    }


# -------------------------
# AUTO STOCK DEDUCTION (ORDER)
# -------------------------
def deduct_stock(db, order_items: list):

    for item in order_items:
        inventory = db.query(Inventory).filter(
            Inventory.product_id == item.product_id
        ).first()

        if not inventory:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not in inventory")

        if inventory.quantity < item.quantity:
            raise HTTPException(status_code=400, detail=f"Low stock for product {item.product_id}")

        inventory.quantity -= item.quantity

    db.commit()

    return {"message": "Stock deducted for order successfully"}


# -------------------------
# LOW STOCK CHECK
# -------------------------
def low_stock_alert(db, threshold: int = 5):

    low_stock_items = db.query(Inventory).filter(
        Inventory.quantity <= threshold
    ).all()

    return [
        {
            "product_id": item.product_id,
            "stock": item.quantity
        }
        for item in low_stock_items
    ]