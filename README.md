---
changed 
## 🐳 Running with Docker Compose


You can run the entire stack (API + PostgreSQL) using Docker Compose. This is the recommended way for local development, testing, and CI/CD.

### 1. Build and start services

```bash
docker-compose up --build
```

This will:
- Start a PostgreSQL database (with persistent volume)
- Build and run the FastAPI app (runs migrations automatically)


The API will be available at: http://localhost:8001 (or your Docker host IP, e.g., http://192.168.45.149:8001)

### 2. Stopping services

```bash
docker-compose down
```


### 3. docker-compose.yml reference (actual setup)

```yaml
version: "3.8"

services:
  app:
    build: .
    container_name: fastapi-app
    ports:
      - "8001:8000"
    depends_on:
      - db
    command: >
      sh -c "while ! nc -z db 5432; do sleep 1; done; alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"

  db:
    image: postgres:15-alpine
    container_name: postgres-db
    ports:
      - "5433:5432"
    environment:
      POSTGRES_PASSWORD: 1234
      POSTGRES_DB: hotelmanagement
```
# 🏨 HotelManagement API

A production-grade hotel booking system built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Alembic**.

---

## 🚀 Quick Start

### 1. Clone & install dependencies

```bash
git clone <repo-url>
cd hotelmanagement
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env with your PostgreSQL credentials and secret key
```

---

## 📬 API Testing with Postman

A ready-to-use Postman collection is included:

- **HotelManagement.postman_collection.json**

Import this file into Postman to try all endpoints with example requests and responses. Update the `base_url` variable if your server runs on a different host or port.

### 3. Run Alembic migrations

```bash
# Apply initial schema
alembic upgrade head
```

### 4. Start the server

```bash
uvicorn app.main:app --reload
```

Visit: `http://localhost:8001/docs` (or your Docker host IP, e.g., `http://192.168.45.149:8001/docs`) for interactive Swagger UI.

---

## 🤖 CI/CD Pipeline

This project uses Jenkins for CI/CD automation. Webhooks (with ngrok) are set up to trigger builds and deployments automatically on code push.

- Jenkins pulls the latest code, builds Docker images, runs migrations, and deploys containers.
- Webhook + ngrok integration enables external Git events to trigger Jenkins jobs securely.

**Deployment URL example:**

    http://192.168.45.149:8001/docs

You can access the API and Swagger UI at this address after a successful CI/CD pipeline run.

---

## 🗄️ Database Migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Roll back last migration
alembic downgrade -1

# Create a new migration
alembic revision --autogenerate -m "your description"

# View migration history
alembic history
```

### Migrations included

| Revision                    | Description                                    |
| --------------------------- | ---------------------------------------------- |
| `001_initial`               | Creates users, hotels, rooms, bookings tables  |
| `002_add_hotel_description` | Adds `description` to hotels, `phone` to users |

---

## 🌐 API Endpoints

### Auth

| Method | Endpoint         | Auth   | Description             |
| ------ | ---------------- | ------ | ----------------------- |
| POST   | `/auth/register` | Public | Register a new user     |
| POST   | `/auth/login`    | Public | Login and get JWT token |

### Users

| Method | Endpoint             | Auth     | Description              |
| ------ | -------------------- | -------- | ------------------------ |
| GET    | `/users/me`          | Required | Get current user profile |
| GET    | `/users/me/bookings` | Required | List my bookings         |

### Hotels

| Method | Endpoint       | Auth       | Description     |
| ------ | -------------- | ---------- | --------------- |
| POST   | `/hotels`      | Required   | Create a hotel  |
| GET    | `/hotels`      | Public     | List all hotels |
| GET    | `/hotels/{id}` | Public     | Get hotel by ID |
| DELETE | `/hotels/{id}` | Admin only | Delete a hotel  |

### Rooms

| Method | Endpoint                   | Auth     | Description           |
| ------ | -------------------------- | -------- | --------------------- |
| POST   | `/hotels/{hotel_id}/rooms` | Required | Add a room to a hotel |
| GET    | `/hotels/{hotel_id}/rooms` | Public   | List rooms in a hotel |

### Bookings

| Method | Endpoint    | Auth     | Description      |
| ------ | ----------- | -------- | ---------------- |
| POST   | `/bookings` | Required | Create a booking |

---

## 🔐 Authentication

1. Register: `POST /auth/register`
2. Login: `POST /auth/login` → receive JWT token
3. Use token in header: `Authorization: Bearer <token>`

### Roles

- **user** — can create hotels, rooms, and bookings
- **admin** — can also delete hotels

To make a user an admin, update the `role` column directly in the database.

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

Tests use an **in-memory SQLite** database — no PostgreSQL needed for testing.

---

## 📁 Project Structure

```
hotelmanagement/
├── app/
│   ├── main.py              # FastAPI app + router registration
│   ├── core/
│   │   ├── config.py        # Settings via pydantic-settings
│   │   ├── security.py      # JWT + bcrypt
│   │   └── database.py      # SQLAlchemy engine + Base
│   ├── models/              # SQLAlchemy ORM models
│   ├── schemas/             # Pydantic request/response schemas
│   ├── routers/             # Route handlers (thin layer)
│   ├── services/            # Business logic
│   ├── dependencies/        # FastAPI dependency injection
│   ├── utils/               # Custom exceptions + handlers
│   └── background/          # Background task functions
├── alembic/                 # Migrations
├── tests/                   # Pytest test suite
├── requirements.txt
├── alembic.ini
└── .env.example
```

---

## ⚙️ Background Tasks

When a booking is created, two background tasks fire automatically:

- **Email confirmation** — logs a simulated email to the user
- **Audit log** — logs the booking event for audit trail

In production, replace the stubs in `app/background/tasks.py` with real email (SendGrid/SES) and logging (Datadog/CloudWatch) integrations.

---

## 🛡️ Error Handling

| Scenario                  | Status Code   |
| ------------------------- | ------------- |
| Resource not found        | `404`         |
| Unauthorized / wrong role | `403`         |
| Overlapping bookings      | `409`         |
| Invalid request / dates   | `400` / `422` |
| Server error              | `500`         |
