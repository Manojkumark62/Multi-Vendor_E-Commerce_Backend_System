from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from dependencies.auth import super_admin_required

from services.audit_log import (
    get_all_logs,
    get_by_action,
    get_by_user,
    get_by_module
)

from schemas.audit_log import AuditLogResponse


router = APIRouter(prefix="/audit-logs", tags=["Audit Logs"])


# =========================
# ALL LOGS
# =========================

@router.get("/", response_model=list[AuditLogResponse])
def all_logs(db: Session = Depends(get_db), user=Depends(super_admin_required)):
    return get_all_logs(db)


# =========================
# USER LOGIN LOGS
# =========================

@router.get("/login", response_model=list[AuditLogResponse])
def login_logs(db: Session = Depends(get_db), user=Depends(super_admin_required)):
    return get_by_action(db, "USER_LOGIN")


# =========================
# PRODUCT LOGS
# =========================

@router.get("/products", response_model=list[AuditLogResponse])
def product_logs(db: Session = Depends(get_db), user=Depends(super_admin_required)):
    return get_by_module(db, "PRODUCT")


# =========================
# ORDER LOGS
# =========================

@router.get("/orders", response_model=list[AuditLogResponse])
def order_logs(db: Session = Depends(get_db), user=Depends(super_admin_required)):
    return get_by_module(db, "ORDER")


# =========================
# FILTER BY ACTION
# =========================

@router.get("/action/{action}", response_model=list[AuditLogResponse])
def by_action(action: str, db: Session = Depends(get_db), user=Depends(super_admin_required)):
    return get_by_action(db, action)


# =========================
# FILTER BY USER
# =========================

@router.get("/user/{user_id}", response_model=list[AuditLogResponse])
def by_user(user_id: int, db: Session = Depends(get_db), user=Depends(super_admin_required)):
    return get_by_user(db, user_id)