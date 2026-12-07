from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.shipment_schema import ShipmentCreate
from services.logistic_service import LogisticService

router = APIRouter()

@router.post("/", response_model=None)
def create_shipment(shipment: ShipmentCreate, db: Session = Depends(get_db)):
    return LogisticService.create_shipment(db, shipment)

@router.get("/")
def list_shipments(db: Session = Depends(get_db)):
    return LogisticService.list_shipments(db)

@router.get("/{shipment_id}")
def get_shipment(shipment_id: int, db: Session = Depends(get_db)):
    return LogisticService.get_shipment(db, shipment_id)