
"""
This module defines Pydantic schemas for room creation and response models.
"""
from pydantic import BaseModel, Field


class RoomCreate(BaseModel):
    """
    Schema for creating a room, including room number, price, and availability.
    """
    room_number: str = Field(min_length=1, max_length=10)
    price: float = Field(gt=0, le=100000)
    is_available: bool = True


class RoomResponse(BaseModel):
    """
    Schema for returning room information in API responses.
    """
    id: int
    hotel_id: int
    room_number: str
    price: float
    is_available: bool

    model_config = {"from_attributes": True}