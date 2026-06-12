from pydantic import BaseModel


# ============================================
# ADMIN DASHBOARD
# ============================================

class AdminDashboardResponse(BaseModel):
    total_users: int
    total_vendors: int
    total_products: int
    total_orders: int
    total_revenue: float

    class Config:
        from_attributes = True


# ============================================
# REVENUE REPORT
# ============================================

class RevenueReportResponse(BaseModel):
    total_orders: int
    total_revenue: float
    average_order_value: float

    class Config:
        from_attributes = True


# ============================================
# VENDOR DASHBOARD
# ============================================

class VendorDashboardResponse(BaseModel):
    vendor_id: int
    total_products: int
    total_orders: int
    revenue_generated: float
    average_order_value: float

    class Config:
        from_attributes = True