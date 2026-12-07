from fastapi.testclient import TestClient
from main import app
import datetime

client = TestClient(app)

def test_shipment_creation_and_rejection():
    future_date = (datetime.datetime.utcnow() + datetime.timedelta(days=15)).isoformat()
    prod = client.post("/api/inventory/products", json={
        "sku": "MEAT-001",
        "name": "لحم مبرد",
        "category": "لحوم",
        "quantity": 20,
        "max_temperature": 2.0,
        "expiry_date": future_date
    }).json()

    # شحنة بحرارة مرتفعة يتم رفضها تلقائياً
    ship_rej = client.post("/api/shipments/", json={
        "tracking_number": "TRK-999",
        "product_id": prod["id"],
        "quantity": 5,
        "destination": "الرياض",
        "recorded_temp": 9.0
    })
    assert ship_rej.status_code == 200
    assert ship_rej.json()["status"] == "REJECTED"

def test_invalid_shipment_quantity():
    res = client.post("/api/shipments/", json={
        "tracking_number": "TRK-ERR",
        "product_id": 9999,
        "quantity": -5,
        "destination": "الدمام",
        "recorded_temp": 1.0
    })
    assert res.status_code == 422

def test_rbac_user_registration():
    res = client.post("/api/auth/register", json={
        "username": "ahmed_admin",
        "password": "secretpassword",
        "role": "admin"
    })
    assert res.status_code == 200
    assert res.json()["role"] == "admin"
