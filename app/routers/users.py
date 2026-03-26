
"""
This module defines API endpoints for user-related operations, such as retrieving the current user's bookings.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_user
from app.dependencies.db import get_db
from app.models.user import User
from app.schemas.booking import BookingResponse
from app.services.booking_service import get_user_bookings

router = APIRouter(prefix="/users", tags=["Bookings"])


@router.get("/me/bookings", response_model=list[BookingResponse])
def get_my_bookings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Retrieve all bookings for the currently authenticated user.
    Args:
        current_user (User): The currently authenticated user.
        db (Session): Database session dependency.
    Returns:
        list[Booking]: List of bookings for the user.
    """
    return get_user_bookings(db, current_user.id)
