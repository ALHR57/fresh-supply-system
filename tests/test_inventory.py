from fastapi.testclient import TestClient
from main import app
import datetime

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200

def test_register_and_audit_product():
    future_date = (datetime.datetime.utcnow() + datetime.timedelta(days=10)).isoformat()
    res = client.post("/api/inventory/products", json={
        "sku": "MILK-001",
        "name": "حليب طازج",
        "category": "ألبان",
        "quantity": 50,
        "max_temperature": 4.0,
        "expiry_date": future_date
    })
    assert res.status_code == 200
    prod_id = res.json()["id"]

    # فحص حرارة طبيعية
    audit_ok = client.post(f"/api/inventory/audit/{prod_id}?current_temp=3.0")
    assert audit_ok.json()["status"] == "NORMAL"

    # فحص تجاوز الحرارة (تنبيه)
    audit_alert = client.post(f"/api/inventory/audit/{prod_id}?current_temp=8.5")
    assert audit_alert.json()["status"] == "ALERT"

def test_duplicate_sku_error():
    future_date = (datetime.datetime.utcnow() + datetime.timedelta(days=5)).isoformat()
    res = client.post("/api/inventory/products", json={
        "sku": "MILK-001",
        "name": "حليب مكرر",
        "category": "ألبان",
        "quantity": 10,
        "max_temperature": 4.0,
        "expiry_date": future_date
    })
    assert res.status_code == 400
