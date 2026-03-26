from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.orm import Session

from app.background.tasks import log_booking_event, send_booking_confirmation
from app.dependencies.auth import get_current_user
from app.dependencies.db import get_db
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingResponse
from app.services.booking_service import create_booking

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("", response_model=BookingResponse, status_code=201)
def make_booking(
    data: BookingCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    booking = create_booking(db, data, current_user)

    background_tasks.add_task(
        send_booking_confirmation,
        current_user.email,
        booking.id,
        booking.room_id,
    )
    background_tasks.add_task(
        log_booking_event,
        current_user.id,
        booking.id,
        "created",
    )

    return booking