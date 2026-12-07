from fastapi import HTTPException
from models.product import ProductModel

class InventoryService:
    @staticmethod
    def audit_storage_conditions(db, product_id, current_temp):
        product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
        if product is None:
            raise HTTPException(status_code=404, detail="Product not found")

        max_allowed = product.max_temperature
        status = "ALERT" if current_temp > max_allowed else "NORMAL"
        return {
            "status": status,
            "current_temp": current_temp,
            "max_allowed": max_allowed,
        }

    @staticmethod
    def register_product(db, product_data):
        if hasattr(product_data, "model_dump"):
            values = product_data.model_dump()
        else:
            values = product_data.dict()

        existing = db.query(ProductModel).filter(ProductModel.sku == values["sku"]).first()
        if existing is not None:
            raise HTTPException(status_code=400, detail="Product already exists")

        product = ProductModel(**values)
        db.add(product)
        db.commit()
        db.refresh(product)
        return product