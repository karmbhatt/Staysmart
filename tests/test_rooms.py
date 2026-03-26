"""
Room-related tests for the hotel management API.
"""
from .test_examples import register_and_login, auth_headers

def test_create_room_authenticated(client):
    token = register_and_login(client)
    hotel_resp = client.post("/hotels", json={"name": "Test Hotel", "location": "Test City"}, headers=auth_headers(token))
    hotel = hotel_resp.json()
    resp = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "101", "price": 1000.0},
        headers=auth_headers(token),
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["room_number"] == "101"
    assert data["price"] == 1000.0
    assert data["hotel_id"] == hotel["id"]

def test_list_rooms_public(client):
    token = register_and_login(client)
    hotel_resp = client.post("/hotels", json={"name": "Test Hotel 2", "location": "Test City 2"}, headers=auth_headers(token))
    hotel = hotel_resp.json()
    client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "102", "price": 1200.0},
        headers=auth_headers(token),
    )
    resp = client.get(f"/hotels/{hotel['id']}/rooms")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
