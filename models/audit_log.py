from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=True)

    action = Column(String(100), nullable=False)

    entity = Column(String(50), nullable=True)   # Product, Order, User, etc.

    description = Column(String(255), nullable=True)

    timestamp = Column(DateTime, default=datetime.utcnow)