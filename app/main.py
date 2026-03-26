from fastapi import FastAPI

from app.routers import auth, bookings, hotels, rooms, users
from app.utils.handlers import register_exception_handlers

app = FastAPI(
    title="HotelManagement API",
    description="Production-grade hotel booking system",
    version="1.0.0",
)

register_exception_handlers(app)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(hotels.router)
app.include_router(rooms.router)
app.include_router(bookings.router)
