
"""
This module defines Pydantic schemas for booking creation and response models.
"""
from datetime import date
from pydantic import BaseModel, Field, model_validator


class BookingCreate(BaseModel):
    """
    Schema for creating a booking, including validation for dates and room ID.
    """
    room_id: int = Field(gt=0)
    from_date: date
    to_date: date

    @model_validator(mode="after")
    def validate_dates(self):
        """
        Validate that the booking dates are logical and within allowed limits.
        Raises:
            ValueError: If the date constraints are not met.
        Returns:
            BookingCreate: The validated booking instance.
        """
        if self.from_date >= self.to_date:
            raise ValueError("to_date must be after from_date")
        if self.from_date < date.today():
            raise ValueError("from_date cannot be in the past")
        if (self.to_date - self.from_date).days > 30:
            raise ValueError("Booking cannot exceed 30 days")
        return self


class BookingResponse(BaseModel):
    """
    Schema for returning booking information in API responses.
    """
    id: int
    user_id: int
    room_id: int
    from_date: date
    to_date: date
    status: str

    model_config = {"from_attributes": True}