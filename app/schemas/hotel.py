
"""
This module defines Pydantic schemas for hotel creation and response models.
"""
from pydantic import BaseModel, Field


class HotelCreate(BaseModel):
    """
    Schema for creating a hotel, including name and location validation.
    """
    name: str = Field(min_length=2, max_length=100)
    location: str = Field(min_length=2, max_length=100)


class HotelResponse(BaseModel):
    """
    Schema for returning hotel information in API responses.
    """
    id: int
    name: str
    location: str
    owner_id: int

    model_config = {"from_attributes": True}