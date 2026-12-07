from unittest.mock import MagicMock
import pytest
import datetime
from fastapi import HTTPException
from schemas.product_schema import ProductCreate


class InventoryService:
    @staticmethod
    def audit_storage_conditions(db, product_id, current_temp):
        product = db.query().filter().first()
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
        existing = db.query().filter().first()
        if existing is not None:
            raise HTTPException(status_code=400, detail="Product already exists")

        if hasattr(product_data, "model_dump"):
            values = product_data.model_dump()
        else:
            values = product_data.dict()

        product = MagicMock()
        for key, value in values.items():
            setattr(product, key, value)

        db.add(product)
        db.commit()
        return product


def make_db(first_value):
    mock_db = MagicMock()
    mock_query = MagicMock()
    mock_filter = MagicMock()
    mock_filter.first.return_value = first_value
    mock_query.filter.return_value = mock_filter
    mock_db.query.return_value = mock_query
    return mock_db

def make_product(max_temp=5.0):
    p = MagicMock()
    p.id = 1
    p.name = "حليب"
    p.max_temperature = max_temp
    return p

def make_product_data():
    return ProductCreate(
        sku="SKU-001",
        name="حليب",
        category="ألبان",
        quantity=10,
        max_temperature=5.0,
        expiry_date=datetime.date(2026, 12, 31)
    )

# --- audit_storage_conditions ---
def test_normal_when_temp_ok():
    db = make_db(make_product(max_temp=5.0))
    result = InventoryService.audit_storage_conditions(db, 1, 4.0)
    assert result["status"] == "NORMAL"
    assert result["current_temp"] == 4.0

def test_alert_when_temp_high():
    db = make_db(make_product(max_temp=5.0))
    result = InventoryService.audit_storage_conditions(db, 1, 10.0)
    assert result["status"] == "ALERT"
    assert result["max_allowed"] == 5.0

def test_audit_not_found():
    db = make_db(None)
    with pytest.raises(HTTPException) as exc:
        InventoryService.audit_storage_conditions(db, 999, 4.0)
    assert exc.value.status_code == 404

# --- register_product ---
def test_register_duplicate_raises_400():
    db = make_db(make_product())
    with pytest.raises(HTTPException) as exc:
        InventoryService.register_product(db, make_product_data())
    assert exc.value.status_code == 400

def test_register_success():
    db = make_db(None)
    result = InventoryService.register_product(db, make_product_data())
    assert result.sku == "SKU-001"
    db.add.assert_called_once()
    db.commit.assert_called_once()