import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import routes

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_db():
    routes.customers_db.clear()
    routes._next_id = 1
    yield

@pytest.fixture
def auth_headers():
    r = client.post("/api/v1/auth/login",
                    json={"username": "admin", "password": "secret"})
    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_login_success():
    r = client.post("/api/v1/auth/login",
                    json={"username": "admin", "password": "secret"})
    assert r.status_code == 200
    assert "access_token" in r.json()

def test_login_bad_credentials():
    r = client.post("/api/v1/auth/login",
                    json={"username": "admin", "password": "wrong"})
    assert r.status_code == 401

def test_access_without_token_401():
    r = client.get("/api/v1/customers")
    assert r.status_code == 401

def test_access_with_valid_token(auth_headers):
    r = client.get("/api/v1/customers", headers=auth_headers)
    assert r.status_code == 200
    assert r.json() == []

def test_create_customer_201(auth_headers):
    payload = {"name": "ООО Ромашка", "email": "romashka@example.com",
               "phone": "+79991234567", "segment": "VIP"}
    r = client.post("/api/v1/customers", json=payload, headers=auth_headers)
    assert r.status_code == 201
    body = r.json()
    assert body["id"] == 1 and body["email"] == "romashka@example.com"

def test_list_customers_pagination(auth_headers):
    for i in range(3):
        client.post("/api/v1/customers", headers=auth_headers, json={
            "name": f"Клиент {i}", "email": f"c{i}@example.com",
            "phone": "+79990000000", "segment": "New"})
    r = client.get("/api/v1/customers?skip=0&limit=2", headers=auth_headers)
    assert r.status_code == 200 and len(r.json()) == 2

def test_get_nonexistent_404(auth_headers):
    r = client.get("/api/v1/customers/999", headers=auth_headers)
    assert r.status_code == 404

def test_update_customer(auth_headers):
    client.post("/api/v1/customers", headers=auth_headers, json={
        "name": "Старое", "email": "old@example.com",
        "phone": "+79990000001", "segment": "Standard"})
    r = client.put("/api/v1/customers/1", headers=auth_headers, json={
        "name": "Новое", "email": "new@example.com",
        "phone": "+79990000002", "segment": "VIP"})
    assert r.status_code == 200 and r.json()["segment"] == "VIP"

def test_delete_customer(auth_headers):
    client.post("/api/v1/customers", headers=auth_headers, json={
        "name": "Удаляемый", "email": "del@example.com",
        "phone": "+79990000003", "segment": "New"})
    assert client.delete("/api/v1/customers/1", headers=auth_headers).status_code == 204
    assert client.get("/api/v1/customers/1", headers=auth_headers).status_code == 404

def test_invalid_email_422(auth_headers):
    r = client.post("/api/v1/customers", headers=auth_headers, json={
        "name": "Тест", "email": "not-an-email",
        "phone": "+79991234567", "segment": "New"})
    assert r.status_code == 422
