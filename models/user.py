from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(150), unique=True, index=True)
    password = Column(String(255))
    phone = Column(String(20), unique=True, nullable=True)
    role_id = Column(Integer, ForeignKey("roles.id"))
    status = Column(Boolean, default=True)
    reset_token = Column(String(255), nullable=True)

    role = relationship("Role", back_populates="users")
    vendor = relationship("Vendor", back_populates="user", uselist=False)
    orders = relationship("Order", back_populates="user")  # Fixed: single line
    cart = relationship("Cart", back_populates="user", uselist=False)  # Fixed: single line