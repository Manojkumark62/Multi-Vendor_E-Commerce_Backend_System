from sqlalchemy import func
from fastapi import HTTPException

from models.user import User
from models.vendor import Vendor
from models.product import Product
from models.order import Order
from models.order_item import OrderItem


def admin_dashboard(db):
    total_users = db.query(User).count()
    total_vendors = db.query(Vendor).count()
    total_products = db.query(Product).count()
    total_orders = db.query(Order).count()

    total_revenue = db.query(
        func.coalesce(func.sum(Order.total_amount), 0)
    ).scalar()

    return {
        "total_users": total_users,
        "total_vendors": total_vendors,
        "total_products": total_products,
        "total_orders": total_orders,
        "total_revenue": float(total_revenue)
    }


def revenue_report(db):
    total_orders = db.query(Order).count()

    total_revenue = db.query(
        func.coalesce(func.sum(Order.total_amount), 0)
    ).scalar()

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    return {
        "total_orders": total_orders,
        "total_revenue": float(total_revenue),
        "average_order_value": float(average_order_value)
    }


def vendor_dashboard(db, vendor_id):
    vendor = db.query(Vendor).filter(
        Vendor.id == vendor_id
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    total_products = db.query(Product).filter(
        Product.vendor_id == vendor_id
    ).count()

    total_orders = db.query(OrderItem).join(Product).filter(
        Product.vendor_id == vendor_id
    ).count()

    revenue_generated = db.query(
        func.coalesce(
            func.sum(
                OrderItem.quantity * OrderItem.price
            ),
            0
        )
    ).join(Product).filter(
        Product.vendor_id == vendor_id
    ).scalar()

    # Calculate average order value
    average_order_value = (
        float(revenue_generated) / total_orders
        if total_orders > 0 else 0
    )

    return {
        "vendor_id": vendor_id,
        "total_products": total_products,
        "total_orders": total_orders,
        "revenue_generated": float(revenue_generated),
        "average_order_value": round(average_order_value, 2)
    }