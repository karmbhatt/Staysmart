"""
Booking-related tests for the hotel management API.
"""
from datetime import date, timedelta
from .test_examples import register_and_login, auth_headers

def test_booking_flow(client):
    token = register_and_login(client, "booker@test.com")
    headers = auth_headers(token)
    hotel = client.post("/hotels", json={"name": "Beach Resort", "location": "Goa"}, headers=headers).json()
    room = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "101", "price": 2500.0},
        headers=headers,
    ).json()
    from_date = (date.today() + timedelta(days=5)).isoformat()
    to_date = (date.today() + timedelta(days=8)).isoformat()
    booking_resp = client.post(
        "/bookings",
        json={"room_id": room["id"], "from_date": from_date, "to_date": to_date},
        headers=headers,
    )
    assert booking_resp.status_code == 201
    booking = booking_resp.json()
    assert booking["status"] == "confirmed"
    assert booking["room_id"] == room["id"]

def test_overlapping_booking_rejected(client):
    token = register_and_login(client, "overlap@test.com")
    headers = auth_headers(token)
    hotel = client.post("/hotels", json={"name": "City Inn", "location": "Delhi"}, headers=headers).json()
    room = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "202", "price": 1800.0},
        headers=headers,
    ).json()
    from_date = (date.today() + timedelta(days=10)).isoformat()
    to_date = (date.today() + timedelta(days=15)).isoformat()
    payload = {"room_id": room["id"], "from_date": from_date, "to_date": to_date}
    resp1 = client.post("/bookings", json=payload, headers=headers)
    assert resp1.status_code == 201
    resp2 = client.post("/bookings", json=payload, headers=headers)
    assert resp2.status_code == 409

def test_invalid_dates_rejected(client):
    token = register_and_login(client, "dates@test.com")
    headers = auth_headers(token)
    hotel = client.post("/hotels", json={"name": "My Hotel", "location": "NY"}, headers=headers).json()
    room = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "303", "price": 500.0},
        headers=headers,
    ).json()
    resp = client.post(
        "/bookings",
        json={
            "room_id": room["id"],
            "from_date": (date.today() + timedelta(days=5)).isoformat(),
            "to_date": (date.today() + timedelta(days=2)).isoformat(),
        },
        headers=headers,
    )
    assert resp.status_code == 422

def test_get_my_bookings(client):
    token = register_and_login(client, "mybookings@test.com")
    headers = auth_headers(token)
    hotel = client.post("/hotels", json={"name": "Resort", "location": "Mumbai"}, headers=headers).json()
    room = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "404", "price": 3200.0},
        headers=headers,
    ).json()
    from_date = (date.today() + timedelta(days=3)).isoformat()
    to_date = (date.today() + timedelta(days=6)).isoformat()
    client.post(
        "/bookings",
        json={"room_id": room["id"], "from_date": from_date, "to_date": to_date},
        headers=headers,
    )
    resp = client.get("/users/me/bookings", headers=headers)
    assert resp.status_code == 200
    assert len(resp.json()) == 1
