from fastapi import HTTPException
from models.review import Review
from models.product import Product

def add_review(db, payload):
    product = db.query(Product).filter(Product.id == payload.product_id).first()  # Fixed: single line
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")  # Fixed: single line
    review = Review(user_id=payload.user_id, product_id=payload.product_id, rating=payload.rating, comment=payload.comment)  # Fixed: single line
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


def update_review(db, review_id, payload):
    review = db.query(Review).filter(Review.id == review_id).first()  # Fixed: single line
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")  # Fixed: single line
    review.rating = payload.rating
    review.comment = payload.comment  # Fixed: changed 'review' to 'comment'
    db.commit()
    return {"message": "Review updated"}  # Fixed: single line


def delete_review(db, review_id):
    review = db.query(Review).filter(Review.id == review_id).first()  # Fixed: single line
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")  # Fixed: single line
    db.delete(review)
    db.commit()
    return {"message": "Review deleted"}  # Fixed: single line


def product_rating(db, product_id):
    reviews = db.query(Review).filter(Review.product_id == product_id).all()  # Fixed: single line
    if not reviews:
        return {"average_rating": 0, "total_reviews": 0}  # Fixed: single line
    avg = sum(x.rating for x in reviews) / len(reviews)
    return {"average_rating": round(avg, 2), "total_reviews": len(reviews)}  # Fixed: single line