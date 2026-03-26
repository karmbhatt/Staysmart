
"""
This module contains example or legacy tests for the hotel management API. Most tests have been split into feature-specific files.
"""
from datetime import date, timedelta


# ─── Helpers ────────────────────────────────────────────────────────────────

def register_and_login(client, email="test@example.com", password="secret123"):
    """
    Helper to register a user and log in, returning the access token.
    Args:
        client: The FastAPI test client.
        email (str): The user's email.
        password (str): The user's password.
    Returns:
        str: The JWT access token.
    """
    client.post("/auth/register", json={"email": email, "password": password})
    resp = client.post("/auth/login", json={"email": email, "password": password})
    return resp.json()["access_token"]


def auth_headers(token):
    """
    Helper to generate authorization headers for authenticated requests.
    Args:
        token (str): The JWT access token.
    Returns:
        dict: Authorization header dictionary.
    """
    return {"Authorization": f"Bearer {token}"}


# ─── Auth tests ─────────────────────────────────────────────────────────────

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
    # password must be min 6 chars to pass pydantic validation
    client.post("/auth/register", json={"email": "x@test.com", "password": "correctpass"})
    resp = client.post("/auth/login", json={"email": "x@test.com", "password": "wrongpass"})
    assert resp.status_code == 403  # wrong password → 403


# ─── Hotel tests ─────────────────────────────────────────────────────────────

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
    assert resp.status_code == 401  # no token → 401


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


# ─── Booking tests ─────────────────────────────────────────────────────────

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

    # name and location must be min 2 chars
    hotel = client.post("/hotels", json={"name": "My Hotel", "location": "NY"}, headers=headers).json()
    room = client.post(
        f"/hotels/{hotel['id']}/rooms",
        json={"room_number": "303", "price": 500.0},
        headers=headers,
    ).json()

    # to_date before from_date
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