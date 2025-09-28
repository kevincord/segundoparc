from fastapi.testclient import TestClient
from src.main import app
from src.db.session import Base, engine

Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_crud():
    payload = {"nombre":"Oreja","sku":"PAN-9001","categoria":"Pan","precio_unitario":1.35,"stock":10}
    r = client.post("/api/v1/productos/", json=payload)
    assert r.status_code == 201, r.text
    data = r.json()
    pid = data["id"]
    

    r = client.get(f"/api/v1/productos/{pid}")
    assert r.status_code == 200

    r = client.put(f"/api/v1/productos/{pid}", json={"stock": 15})
    assert r.status_code == 200
    assert r.json()["stock"] == 15

    r = client.delete(f"/api/v1/productos/{pid}")
    assert r.status_code == 204
