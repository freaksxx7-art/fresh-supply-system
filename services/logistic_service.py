from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.product import ProductModel
from models.shipment import ShipmentModel
from schemas.shipment_schema import ShipmentCreate

class LogisticService:
    @staticmethod
    def create_shipment(db: Session, data: ShipmentCreate):
        product = db.query(ProductModel).filter(ProductModel.id == data.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="المنتج غير موجود.")
        if data.quantity <= 0:
            raise HTTPException(status_code=400, detail="الكمية يجب أن تكون أكبر من صفر.")
        if data.quantity > product.quantity:
            raise HTTPException(status_code=400, detail="الكمية المطلوبة أكبر من المخزون المتاح.")

        # تقرير التلف التلقائي: حرارة الشحنة أعلى من المسموح = تالف
        is_damaged = 0
        shipment_status = "in_transit"
        if data.current_temp is not None and data.current_temp > product.max_temperature:
            is_damaged = 1
            shipment_status = "damaged"

        shipment = ShipmentModel(
            product_id=data.product_id,
            quantity=data.quantity,
            origin=data.origin,
            destination=data.destination,
            status=shipment_status,
            current_temp=data.current_temp,
            is_damaged=is_damaged,
        )
        db.add(shipment)
        db.commit()
        db.refresh(shipment)
        return shipment

    @staticmethod
    def get_shipment(db: Session, shipment_id: int):
        shipment = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
        if not shipment:
            raise HTTPException(status_code=404, detail="الشحنة غير موجودة.")
        return shipment

    @staticmethod
    def list_shipments(db: Session):
        return db.query(ShipmentModel).all()