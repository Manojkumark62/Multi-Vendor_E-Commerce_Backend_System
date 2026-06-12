from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException

from models.order import Order
from models.order_item import OrderItem
from models.cart import Cart
from models.cart_item import CartItem
from models.product import Product
from schemas.orders import OrderStatus


# PLACE ORDER
def place_order(db: Session, user_id: int):

    cart = db.query(Cart).filter(Cart.user_id == user_id).first()

    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    cart_items = db.query(CartItem).filter(CartItem.cart_id == cart.id).all()

    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    # STOCK VALIDATION
    for item in cart_items:

        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        if not product:
            raise HTTPException(
                status_code=404,
                detail=f"Product {item.product_id} not found"
            )

        if product.quantity < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for {product.product_name}. Required: {item.quantity}, Available: {product.quantity}"
            )

    # CREATE ORDER
    order = Order(
        user_id=user_id,
        status=OrderStatus.PENDING,
        total_amount=0
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    total = 0

    # CREATE ORDER ITEMS + DEDUCT STOCK
    for item in cart_items:

        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        line_total = product.price * item.quantity

        total += line_total

        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price=product.price
        )

        db.add(order_item)

        # DEDUCT STOCK
        product.quantity -= item.quantity

        db.add(product)

    order.total_amount = total

    # CLEAR CART
    db.query(CartItem).filter(
        CartItem.cart_id == cart.id
    ).delete()

    db.commit()
    db.refresh(order)

    return order


# CANCEL ORDER
def cancel_order(db: Session, order_id: int):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if order.status == OrderStatus.CANCELLED:
        raise HTTPException(
            status_code=400,
            detail="Order already cancelled"
        )

    order_items = db.query(OrderItem).filter(
        OrderItem.order_id == order.id
    ).all()

    # RESTORE STOCK
    for item in order_items:

        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        if product:
            product.quantity += item.quantity

            db.add(product)

    order.status = OrderStatus.CANCELLED

    db.commit()

    return {
        "message": "Order cancelled successfully. Stock restored."
    }


# ORDER HISTORY
def order_history(db: Session, user_id: int):

    return db.query(Order).options(
        joinedload(Order.items)
    ).filter(
        Order.user_id == user_id
    ).all()


# ORDER DETAILS
def order_details(db: Session, order_id: int):

    order = db.query(Order).options(
        joinedload(Order.items)
    ).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


# UPDATE STATUS
def update_status(db: Session, order_id: int, status: str):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    valid_statuses = [
        OrderStatus.PENDING,
        OrderStatus.CONFIRMED,
        OrderStatus.PACKED,
        OrderStatus.SHIPPED,
        OrderStatus.DELIVERED,
        OrderStatus.CANCELLED
    ]

    if status not in valid_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    order.status = status

    db.commit()
    db.refresh(order)

    return order