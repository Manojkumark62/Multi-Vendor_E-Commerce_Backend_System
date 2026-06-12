from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from services import order as service
from schemas.orders import OrderResponse
from dependencies.auth import customer_required, super_admin_required

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/", response_model=OrderResponse)
def place_order(
    user_id: int,
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.place_order(db, user_id)


@router.put("/cancel/{order_id}")
def cancel_order(
    order_id: int,
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.cancel_order(db, order_id)


@router.get("/history/{user_id}", response_model=list[OrderResponse])
def order_history(
    user_id: int,
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.order_history(db, user_id)


@router.get("/{order_id}", response_model=OrderResponse)
def order_details(
    order_id: int,
    current_user: dict = Depends(customer_required),
    db: Session = Depends(get_db)
):
    return service.order_details(db, order_id)


@router.put("/status/{order_id}")
def update_status(
    order_id: int,
    status: str,
    current_user: dict = Depends(super_admin_required),
    db: Session = Depends(get_db)
):
    return service.update_status(db, order_id, status)