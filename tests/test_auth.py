"""
Authentication-related tests for the hotel management API.
"""
from .test_examples import register_and_login, auth_headers

def test_register_success(client):
    resp = client.post("/auth/register", json={"email": "user@test.com", "password": "pass1234"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "user@test.com"
    assert data["role"] == "user"
    assert "id" in data

def test_register_duplicate_email(client):
    payload = {"email": "dup@test.com", "password": "pass1234"}
    client.post("/auth/register", json=payload)
    resp = client.post("/auth/register", json=payload)
    assert resp.status_code == 400

def test_login_success(client):
    client.post("/auth/register", json={"email": "login@test.com", "password": "mypassword"})
    resp = client.post("/auth/login", json={"email": "login@test.com", "password": "mypassword"})
    assert resp.status_code == 200
    assert "access_token" in resp.json()

def test_login_wrong_password(client):
    client.post("/auth/register", json={"email": "x@test.com", "password": "correctpass"})
    resp = client.post("/auth/login", json={"email": "x@test.com", "password": "wrongpass"})
    assert resp.status_code == 403
