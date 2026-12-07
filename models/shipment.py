from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from core.database import Base
import datetime

class ShipmentModel(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    status = Column(String, default="in_transit", nullable=False)
    current_temp = Column(Float, nullable=True)
    is_damaged = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)