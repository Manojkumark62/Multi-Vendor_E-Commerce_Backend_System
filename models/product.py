from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    product_name = Column(String(200), nullable=False)
    description = Column(String(500))

    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)

    status = Column(String(20), default="Active")

    vendor_id = Column(Integer, ForeignKey("vendors.id"))
    category_id = Column(Integer, ForeignKey("categories.id"))

    vendor = relationship("Vendor", back_populates="products")
    category = relationship("Category", back_populates="products")


    cart_items = relationship("CartItem", back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")
    reviews = relationship("Review", back_populates="product")
    wishlist_items = relationship("Wishlist", back_populates="product")