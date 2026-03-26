
"""
This module defines the SQLAlchemy Room model for hotel rooms.
"""
from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Room(Base):
    """
    SQLAlchemy model for a hotel room.
    Attributes:
        id (int): Primary key.
        hotel_id (int): Foreign key to the hotel.
        room_number (str): Room number or identifier.
        price (float): Price per night for the room.
        is_available (bool): Availability status of the room.
        hotel: Relationship to the Hotel model.
        bookings: Relationship to the Booking model.
    """
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    hotel_id = Column(Integer, ForeignKey("hotels.id"), nullable=False)
    room_number = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    is_available = Column(Boolean, default=True, nullable=False)

    hotel = relationship("Hotel", back_populates="rooms")
    bookings = relationship("Booking", back_populates="room")
