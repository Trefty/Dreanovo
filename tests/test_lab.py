from fastapi.testclient import TestClient
from lab.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "ok"

def test_catalog_item():
    assert client.get("/api/items/1").json()["id"] == 1

def test_missing_item():
    assert client.get("/api/items/999").status_code == 404

def test_valid_payload():
    assert client.post("/api/validate", json={"name":"sample","quantity":2}).status_code == 200

def test_invalid_quantity():
    assert client.post("/api/validate", json={"name":"sample","quantity":101}).status_code == 422

def test_extra_field():
    assert client.post("/api/validate", json={"name":"sample","quantity":2,"unexpected":True}).status_code == 422

def test_strict_quantity():
    assert client.post("/api/validate", json={"name":"sample","quantity":"2"}).status_code == 422

def test_protected(monkeypatch):
    monkeypatch.setenv("LAB_TOKEN","synthetic-test-token")
    assert client.get("/api/protected").status_code == 401
    assert client.get("/api/protected",headers={"X-Lab-Token":"wrong"}).status_code == 401
    assert client.get("/api/protected",headers={"X-Lab-Token":"synthetic-test-token"}).status_code == 200

def test_missing_token_config(monkeypatch):
    monkeypatch.delenv("LAB_TOKEN",raising=False)
    assert client.get("/api/protected").status_code == 503

def test_security_headers():
    response=client.get("/health")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
