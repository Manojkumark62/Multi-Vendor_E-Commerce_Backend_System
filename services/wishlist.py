from models.wishlist import Wishlist

def add_wishlist(db, payload):
    item = Wishlist(user_id=payload.user_id, product_id=payload.product_id)  # Fixed: single line
    db.add(item)
    db.commit()
    return {"message": "Added to wishlist"}  # Fixed: single line

def remove_wishlist(db, user_id, product_id):
    item = db.query(Wishlist).filter(Wishlist.user_id == user_id, Wishlist.product_id == product_id).first()  # Fixed: single line
    if item:
        db.delete(item)
        db.commit()
    return {"message": "Removed from wishlist"}  # Fixed: single line

def view_wishlist(db, user_id):
    return db.query(Wishlist).filter(Wishlist.user_id == user_id).all()  # Fixed: single line