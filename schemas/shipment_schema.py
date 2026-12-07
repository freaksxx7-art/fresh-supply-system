from pydantic import BaseModel
from typing import Optional

class ShipmentCreate(BaseModel):
    product_id: int
    quantity: int
    origin: str
    destination: str
    current_temp: Optional[float] = None

class ShipmentResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    origin: str
    destination: str
    status: str
    current_temp: Optional[float] = None
    is_damaged: int

    class Config:
        from_attributes = True