from pydantic import BaseModel, ConfigDict
from typing import Optional

class ShipmentCreate(BaseModel):
    product_id: int
    quantity: int
    origin: str
    destination: str
    current_temp: Optional[float] = None

class ShipmentOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    origin: str
    destination: str
    status: str
    current_temp: Optional[float] = None
    is_damaged: int

    model_config = ConfigDict(from_attributes=True)