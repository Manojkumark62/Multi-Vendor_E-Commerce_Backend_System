from fastapi import HTTPException
from models.payment import Payment
from models.order import Order
from sqlalchemy.orm import Session
from datetime import datetime


def create_payment(db: Session, payload):

    # 1. Check order exists
    order = db.query(Order).filter(Order.id == payload.order_id).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    # 2. Check order is not cancelled
    if order.status == "Cancelled":
        raise HTTPException(
            status_code=400,
            detail="Order is cancelled"
        )

    # 3. Payment logic (ONLY after validation)
    if payload.amount >= order.total_amount:
        status = "Success"
        order.status = "Paid"

    elif payload.amount < order.total_amount:
        status = "Pending"
        order.status = "Partially Paid"

    else:
        status = "Failed"
        order.status = "Payment Failed"

    # 4. Create payment
    payment = Payment(
        order_id=payload.order_id,
        amount=payload.amount,
        method=payload.method,
        status=status,
        created_at=datetime.utcnow()
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment


def get_payments(db: Session, order_id: int = None):
    query = db.query(Payment)
    if order_id:
        query = query.filter(Payment.order_id == order_id)
    return query.all()


def get_payment_status(db, payment_id: int):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return {
        "payment_id": payment.id,
        "order_id": payment.order_id,
        "status": payment.status,
        "amount": payment.amount,
        "method": payment.method
    }