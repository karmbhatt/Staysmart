
"""
This module defines API endpoints for hotel management, including creation, listing, retrieval, and deletion of hotels.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.auth import get_admin_user, get_current_user
from app.dependencies.db import get_db
from app.models.hotel import Hotel
from app.models.user import User
from app.schemas.hotel import HotelCreate, HotelResponse
from app.utils.exceptions import NotFoundError

router = APIRouter(prefix="/hotels", tags=["Hotels"])


@router.post("", response_model=HotelResponse, status_code=201)
def create_hotel(
    data: HotelCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new hotel with the provided data. Only authenticated users can create hotels.
    Args:
        data (HotelCreate): The hotel data to create.
        db (Session): Database session dependency.
        current_user (User): The currently authenticated user.
    Returns:
        Hotel: The created hotel object.
    """
    hotel = Hotel(**data.model_dump(), owner_id=current_user.id)
    db.add(hotel)
    db.commit()
    db.refresh(hotel)
    return hotel


@router.get("", response_model=list[HotelResponse])
def list_hotels(db: Session = Depends(get_db)):
    """
    Retrieve a list of all hotels.
    Args:
        db (Session): Database session dependency.
    Returns:
        list[Hotel]: List of all hotels.
    """
    return db.query(Hotel).all()


@router.get("/{hotel_id}", response_model=HotelResponse)
def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a hotel by its ID.
    Args:
        hotel_id (int): The ID of the hotel to retrieve.
        db (Session): Database session dependency.
    Returns:
        Hotel: The hotel object if found.
    Raises:
        NotFoundError: If the hotel does not exist.
    """
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise NotFoundError("Hotel")
    return hotel


@router.delete("/{hotel_id}", status_code=204)
def delete_hotel(
    hotel_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    """
    Delete a hotel by its ID. Only admin users can delete hotels.
    Args:
        hotel_id (int): The ID of the hotel to delete.
        db (Session): Database session dependency.
        _ (User): The currently authenticated admin user.
    Raises:
        NotFoundError: If the hotel does not exist.
    """
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise NotFoundError("Hotel")
    db.delete(hotel)
    db.commit()
