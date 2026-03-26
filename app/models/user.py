
"""
This module defines the SQLAlchemy User model for application users.
"""
from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    """
    SQLAlchemy model for an application user.
    Attributes:
        id (int): Primary key.
        email (str): User's email address.
        hashed_password (str): Hashed password for authentication.
        role (str): Role of the user (e.g., user, admin).
        created_at (datetime): Timestamp of user creation.
        hotels: Relationship to the Hotel model.
        bookings: Relationship to the Booking model.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="user", nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    hotels = relationship("Hotel", back_populates="owner")
    bookings = relationship("Booking", back_populates="user")