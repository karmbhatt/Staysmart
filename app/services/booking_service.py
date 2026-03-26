
"""
This module provides booking-related business logic, including booking creation and user booking retrieval.
"""
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.room import Room
from app.models.user import User
from app.schemas.booking import BookingCreate
from app.utils.exceptions import BadRequestError, ConflictError, NotFoundError


def create_booking(db: Session, data: BookingCreate, current_user: User) -> Booking:
    """
    Create a new booking for a user, checking for room availability and overlapping bookings.
    Args:
        db (Session): Database session dependency.
        data (BookingCreate): The booking data to create.
        current_user (User): The user making the booking.
    Returns:
        Booking: The created booking object.
    Raises:
        NotFoundError: If the room does not exist.
        BadRequestError: If the room is not available.
        ConflictError: If there is an overlapping booking.
    """
    room = db.query(Room).filter(Room.id == data.room_id).first()
    if not room:
        raise NotFoundError("Room")
    if not room.is_available:
        raise BadRequestError("Room is not available")

    # Check for overlapping bookings
    overlap = (
        db.query(Booking)
        .filter(
            Booking.room_id == data.room_id,
            Booking.status != "cancelled",
            Booking.from_date < data.to_date,
            Booking.to_date > data.from_date,
        )
        .first()
    )
    if overlap:
        raise ConflictError("Room already booked for the selected dates")

    booking = Booking(
        user_id=current_user.id,
        room_id=data.room_id,
        from_date=data.from_date,
        to_date=data.to_date,
        status="confirmed",
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def get_user_bookings(db: Session, user_id: int) -> list[Booking]:
    """
    Retrieve all bookings for a specific user.
    Args:
        db (Session): Database session dependency.
        user_id (int): The user's ID.
    Returns:
        list[Booking]: List of bookings for the user.
    """
    return db.query(Booking).filter(Booking.user_id == user_id).all()
