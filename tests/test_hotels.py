"""
Hotel-related tests for the hotel management API.
"""
from .test_examples import register_and_login, auth_headers

def test_create_hotel_authenticated(client):
    token = register_and_login(client, "hotelowner@test.com")
    resp = client.post(
        "/hotels",
        json={"name": "Grand Palace", "location": "Paris"},
        headers=auth_headers(token),
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Grand Palace"
    assert data["location"] == "Paris"

def test_create_hotel_unauthenticated(client):
    resp = client.post("/hotels", json={"name": "Test Hotel", "location": "NY"})
    assert resp.status_code == 401

def test_list_hotels_public(client):
    token = register_and_login(client)
    client.post("/hotels", json={"name": "Hotel One", "location": "London"}, headers=auth_headers(token))
    client.post("/hotels", json={"name": "Hotel Two", "location": "Paris"}, headers=auth_headers(token))
    resp = client.get("/hotels")
    assert resp.status_code == 200
    assert len(resp.json()) == 2

def test_delete_hotel_requires_admin(client):
    token = register_and_login(client)
    create_resp = client.post(
        "/hotels", json={"name": "To Delete", "location": "Somewhere"}, headers=auth_headers(token)
    )
    hotel_id = create_resp.json()["id"]
    delete_resp = client.delete(f"/hotels/{hotel_id}", headers=auth_headers(token))
    assert delete_resp.status_code == 403
