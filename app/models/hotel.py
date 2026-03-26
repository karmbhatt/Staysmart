
"""
This module defines the SQLAlchemy Hotel model for hotel entities.
"""
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Hotel(Base):
    """
    SQLAlchemy model for a hotel entity.
    Attributes:
        id (int): Primary key.
        name (str): Name of the hotel.
        location (str): Location of the hotel.
        owner_id (int): Foreign key to the user who owns the hotel.
        owner: Relationship to the User model.
        rooms: Relationship to the Room model.
    """
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    owner = relationship("User", back_populates="hotels")
    rooms = relationship("Room", back_populates="hotel", cascade="all, delete-orphan")
