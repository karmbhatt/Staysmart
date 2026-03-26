
"""
This module defines API endpoints for room management, including creating and listing rooms for hotels.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_user
from app.dependencies.db import get_db
from app.models.hotel import Hotel
from app.models.room import Room
from app.models.user import User
from app.schemas.room import RoomCreate, RoomResponse
from app.utils.exceptions import NotFoundError

router = APIRouter(prefix="/hotels", tags=["Rooms"])


@router.post("/{hotel_id}/rooms", response_model=RoomResponse, status_code=201)
def create_room(
    hotel_id: int,
    data: RoomCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new room for a specific hotel. Only authenticated users can create rooms.
    Args:
        hotel_id (int): The ID of the hotel to add the room to.
        data (RoomCreate): The room data to create.
        db (Session): Database session dependency.
        current_user (User): The currently authenticated user.
    Returns:
        Room: The created room object.
    Raises:
        NotFoundError: If the hotel does not exist.
    """
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise NotFoundError("Hotel")
    room = Room(**data.model_dump(), hotel_id=hotel_id)
    db.add(room)
    db.commit()
    db.refresh(room)
    return room


@router.get("/{hotel_id}/rooms", response_model=list[RoomResponse])
def list_rooms(hotel_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a list of all rooms for a specific hotel.
    Args:
        hotel_id (int): The ID of the hotel whose rooms to list.
        db (Session): Database session dependency.
    Returns:
        list[Room]: List of all rooms for the hotel.
    Raises:
        NotFoundError: If the hotel does not exist.
    """
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise NotFoundError("Hotel")
    return db.query(Room).filter(Room.hotel_id == hotel_id).all()
