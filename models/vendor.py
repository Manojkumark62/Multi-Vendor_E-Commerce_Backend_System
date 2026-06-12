from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    business_name = Column(String(150))
    gst_number = Column(String(50))
    contact_number = Column(String(20))
    address = Column(String(255))
    status = Column(String(20), default="Active")

    user = relationship("User", back_populates="vendor")
    products = relationship("Product", back_populates="vendor")