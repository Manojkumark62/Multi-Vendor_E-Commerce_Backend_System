from sqlalchemy import Column, Integer, ForeignKey, String
from database import Base


class InventoryLog(Base):
    __tablename__ = "inventory_logs"

    id = Column(Integer, primary_key=True)

    product_id = Column(Integer, ForeignKey("products.id"))

    action = Column(String(50))  # stock_in / stock_out
    quantity = Column(Integer)