from models.cart import Cart
from models.cart_item import CartItem
from models.product import Product
from sqlalchemy.orm import Session
from fastapi import HTTPException


# helper: get or create cart
def get_or_create_cart(db: Session, user_id: int):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()

    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    return cart


# ADD ITEM
def add_to_cart(db: Session, payload, current_user):
    cart = get_or_create_cart(db, current_user["user_id"])  # Fixed: changed 'id' to 'user_id' to match JWT token
    product = db.query(Product).filter(Product.id == payload.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == payload.product_id
    ).first()

    if item:
        item.quantity += payload.quantity
    else:
        item = CartItem(
            cart_id=cart.id,
            product_id=payload.product_id,
            quantity=payload.quantity
        )
        db.add(item)

    db.commit()
    db.refresh(cart)

    return cart


# GET CART
def get_cart(db: Session, current_user):
    cart = db.query(Cart).filter(Cart.user_id == current_user["user_id"]).first()  # Fixed: changed 'id' to 'user_id' to match JWT token
    if not cart:
        return {"id": 0, "user_id": current_user["user_id"], "items": []}  # Fixed: changed 'id' to 'user_id' to match JWT token
    return cart


# UPDATE ITEM
def update_cart_item(db: Session, item_id: int, payload):
    item = db.query(CartItem).filter(CartItem.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    item.quantity = payload.quantity
    db.commit()
    db.refresh(item)

    return item


# DELETE ITEM
def delete_cart_item(db: Session, item_id: int):
    item = db.query(CartItem).filter(CartItem.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    db.delete(item)
    db.commit()

    return {"message": "Item removed"}