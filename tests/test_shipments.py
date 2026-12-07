from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import uuid
from core.database import Base, get_db
# استيراد الموديلات قبل إنشاء الجداول - مهم جداً
from models.product import ProductModel
from models.shipment import ShipmentModel
from models.user import UserModel
from main import app

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine)
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def _make_product():
    sku = f"SKU-SHIP-{uuid.uuid4().hex[:8]}"
    r = client.post("/api/inventory/products", json={
        "sku": sku, "name": "طماطم", "category": "خضار",
        "quantity": 100, "max_temperature": 8.0, "expiry_date": "2027-01-01T00:00:00"
    })
    assert r.status_code == 200, r.text
    return r.json()["id"]

def _make_product():
    r = client.post("/api/inventory/products", json={
        "sku": "SKU-SHIP-1", "name": "طماطم", "category": "خضار",
        "quantity": 100, "max_temperature": 8.0, "expiry_date": "2027-01-01T00:00:00"
    })
    assert r.status_code == 200, r.text
    return r.json()["id"]

def test_create_shipment_success():
    pid = _make_product()
    r = client.post("/api/shipments/", json={
        "product_id": pid, "quantity": 10,
        "origin": "الرياض", "destination": "جدة", "current_temp": 5.0
    })
    assert r.status_code == 200, r.text
    assert r.json()["status"] == "in_transit"
    assert r.json()["is_damaged"] == 0

def test_create_shipment_damaged_on_high_temp():
    pid = _make_product()
    r = client.post("/api/shipments/", json={
        "product_id": pid, "quantity": 5,
        "origin": "الرياض", "destination": "جدة", "current_temp": 25.0
    })
    assert r.status_code == 200, r.text
    assert r.json()["status"] == "damaged"
    assert r.json()["is_damaged"] == 1

def test_create_shipment_product_not_found():
    r = client.post("/api/shipments/", json={
        "product_id": 99999, "quantity": 1,
        "origin": "A", "destination": "B", "current_temp": 5.0
    })
    assert r.status_code == 404

def test_create_shipment_invalid_quantity():
    pid = _make_product()
    r = client.post("/api/shipments/", json={
        "product_id": pid, "quantity": 0,
        "origin": "A", "destination": "B", "current_temp": 5.0
    })
    assert r.status_code == 400

def test_create_shipment_exceeds_stock():
    pid = _make_product()
    r = client.post("/api/shipments/", json={
        "product_id": pid, "quantity": 9999,
        "origin": "A", "destination": "B", "current_temp": 5.0
    })
    assert r.status_code == 400

def test_get_shipment_tracking():
    pid = _make_product()
    created = client.post("/api/shipments/", json={
        "product_id": pid, "quantity": 2,
        "origin": "الرياض", "destination": "الدمام", "current_temp": 4.0
    }).json()
    r = client.get(f"/api/shipments/{created['id']}")
    assert r.status_code == 200
    assert r.json()["destination"] == "الدمام"