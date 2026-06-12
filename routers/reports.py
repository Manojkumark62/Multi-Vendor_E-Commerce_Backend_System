from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from dependencies.auth import super_admin_required, vendor_required

from services.reports import (
    admin_dashboard,
    revenue_report,
    vendor_dashboard
)

from schemas.reports import (
    AdminDashboardResponse,
    RevenueReportResponse,
    VendorDashboardResponse
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports & Analytics"]
)


@router.get(
    "/admin-dashboard",
    response_model=AdminDashboardResponse
)
def get_admin_dashboard(
    current_user: dict = Depends(super_admin_required),
    db: Session = Depends(get_db)
):
    return admin_dashboard(db)


@router.get(
    "/revenue-report",
    response_model=RevenueReportResponse
)
def get_revenue_report(
    current_user: dict = Depends(super_admin_required),
    db: Session = Depends(get_db)
):
    return revenue_report(db)


@router.get(
    "/vendor-dashboard/{vendor_id}",
    response_model=VendorDashboardResponse
)
def get_vendor_dashboard(
    vendor_id: int,
    current_user: dict = Depends(vendor_required),
    db: Session = Depends(get_db)
):
    return vendor_dashboard(db, vendor_id)