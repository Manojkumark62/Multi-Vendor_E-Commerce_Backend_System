from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.payment import PaymentCreate, PaymentResponse
from services import payment as service
from dependencies.auth import customer_required, super_admin_required

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/", response_model=PaymentResponse)
def create_payment(
    payload: PaymentCreate, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.create_payment(db, payload)

@router.get("/")
def payment_history(
    order_id: int = None, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.get_payments(db, order_id)

@router.get("/{payment_id}/status")
def payment_status(
    payment_id: int, 
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.get_payment_status(db, payment_id)

