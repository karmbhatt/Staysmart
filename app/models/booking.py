
"""
This module defines the SQLAlchemy Booking model for hotel room bookings.
"""
from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Booking(Base):
    """
    SQLAlchemy model for a hotel room booking.
    Attributes:
        id (int): Primary key.
        user_id (int): Foreign key to the user who made the booking.
        room_id (int): Foreign key to the booked room.
        from_date (date): Start date of the booking.
        to_date (date): End date of the booking.
        status (str): Status of the booking (e.g., pending, confirmed).
        user: Relationship to the User model.
        room: Relationship to the Room model.
    """
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=False)
    from_date = Column(Date, nullable=False)
    to_date = Column(Date, nullable=False)
    status = Column(String, default="pending", nullable=False)

    user = relationship("User", back_populates="bookings")
    room = relationship("Room", back_populates="bookings")