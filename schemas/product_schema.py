from pydantic import BaseModel
from datetime import datetime

class ProductCreate(BaseModel):
    sku: str
    name: str
    category: str
    quantity: int
    max_temperature: float
    expiry_date: datetime

class ProductOut(BaseModel):
    id: int
    sku: str
    name: str
    category: str
    quantity: int
    max_temperature: float
    expiry_date: datetime

    class Config:
        from_attributes = Truepython -m pytest tests/test_inventory.py -v