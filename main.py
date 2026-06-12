from fastapi import FastAPI
import models
from database import Base, engine

from routers.auth import router as auth_router
from routers.vendor import router as vendor_router
from routers.product import router as product_router
from routers.category import router as category_router
from routers.cart import router as cart_router
from routers.orders import router as orders_router
from routers.payment import router as payment_router
from routers.inventory import router as inventory_router
from routers.search import router as search_router
from routers.reports import router as reports_router
from routers.reviews import router as reviews_router
from routers.audit_log import router as audit_log_router
from routers.wishlist import router as wishlist_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Multi-Vendor E-Commerce Backend System",version="1.0.0")


app.include_router(auth_router)
app.include_router(vendor_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(wishlist_router)
app.include_router(orders_router)
app.include_router(payment_router)
app.include_router(inventory_router)
app.include_router(search_router)
app.include_router(reports_router)
app.include_router(reviews_router)
app.include_router(audit_log_router)


@app.get("/")
def root():
    return {"success": True, "message": "Multi-Vendor E-Commerce Backend System API"}  # Fixed: moved to next line

@app.get("/health")
def health_check():
    return {"success": True, "status": "UP"}  # Fixed: moved to next line