from pydantic import BaseModel, ConfigDict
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

    model_config = ConfigDict(from_attributes=True)