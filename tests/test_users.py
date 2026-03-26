"""
User-related tests for the hotel management API.
"""
from .test_examples import register_and_login, auth_headers

def test_get_my_bookings(client):
    token = register_and_login(client, "userbookings@test.com")
    headers = auth_headers(token)
    hotel = client.post("/hotels", json={"name": "User Hotel", "location": "User City"}, headers=headers).json()
    room = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "201", "price": 1500.0},
        headers=headers,
    ).json()
    from datetime import date, timedelta
    from_date = (date.today() + timedelta(days=1)).isoformat()
    to_date = (date.today() + timedelta(days=3)).isoformat()
    client.post(
        "/bookings",
        json={"room_id": room["id"], "from_date": from_date, "to_date": to_date},
        headers=headers,
    )
    resp = client.get("/users/me/bookings", headers=headers)
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
    assert len(resp.json()) >= 1
